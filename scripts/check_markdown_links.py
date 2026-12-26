#!/usr/bin/env python3
"""Check relative Markdown links and heading anchors without network access.

Tracked Markdown files in the working tree are scanned for inline links and
images, excluding archived and generated directories. Absolute URLs (``http:``,
``https:``, ``mailto:`` and other URI schemes) are ignored; relative paths must
exist and Markdown fragments must match a GitHub-style heading anchor.
"""

from __future__ import annotations

import os
import re
import string
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", "archive", "node_modules", "output"}

FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
ANGLE_TARGET_RE = re.compile(r"<((?:\\.|[^<>\\])*)>")
ESCAPED_PUNCTUATION_RE = re.compile(r"\\([" + re.escape(string.punctuation) + r"])")
LABEL_SPECIAL_RE = re.compile(r"!?\[|\]|`+|" + ESCAPED_PUNCTUATION_RE.pattern)
LINK_DESTINATION_RE = re.compile(r"\([ \t]*")
BARE_TARGET_SPECIAL_RE = re.compile(r"\s|[()]|" + ESCAPED_PUNCTUATION_RE.pattern)
LINK_TAIL_RE = re.compile(
    r"""(?:[ \t]+(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\)))?[ \t]*\)"""
)
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
# Consume an escaped tick before matching an opening run, and consume each
# unmatched run whole: neither may hide the next real link.
INLINE_CODE_RE = re.compile(r"\\[\\`]|(`+)(?!`)(.+?)(?<!`)\1(?!`)|`+")


def markdown_files(root: Path) -> list[Path]:
    tracked = subprocess.run(
        [
            "git", "-C", str(root), "ls-files", "--cached", "--deduplicate", "-z",
            "--", ":(icase)*.md", ":(icase)*.markdown",
        ],
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    files = []
    for name in tracked.split(b"\0"):
        if not name:
            continue
        relative = Path(os.fsdecode(name))
        if any(part in SKIP_DIRS for part in relative.parts[:-1]):
            continue
        path = root / relative
        if path.is_file():
            files.append(path)
    return sorted(files)


def logical_lines(text: str) -> list[tuple[int, str]]:
    """Return line number and text pairs with fenced code blocks removed."""
    result: list[tuple[int, str]] = []
    fence_char = ""
    fence_len = 0
    for number, line in enumerate(text.splitlines(), 1):
        if fence_char:
            stripped = line.strip()
            if (
                stripped
                and set(stripped) == {fence_char}
                and len(stripped) >= fence_len
            ):
                fence_char = ""
                fence_len = 0
            continue
        match = FENCE_OPEN_RE.match(line)
        if match:
            fence = match.group(1)
            fence_char = fence[0]
            fence_len = len(fence)
            continue
        result.append((number, line))
    return result


def strip_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub(lambda m: m[2] if m[1] else m[0], line)


def heading_anchors(lines: list[tuple[int, str]]) -> set[str]:
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    for _, line in lines:
        match = HEADING_RE.match(line)
        if not match:
            continue
        slug = slugify(match.group(2))
        if not slug:
            continue
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


def slugify(heading: str) -> str:
    markup = []
    for opener, closer, end, _ in inline_links(heading):
        label_start = opener + (2 if heading[opener] == "!" else 1)
        markup.extend(((opener, label_start), (closer, end)))
    parts = []
    last = 0
    for start, end in sorted(markup):
        parts.append(heading[last:start])
        last = end
    text = "".join((*parts, heading[last:])) if parts else heading
    text = strip_inline_code(text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*~]", "", text)
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def inline_links(line: str) -> Iterator[tuple[int, int, int, str]]:
    """Yield label opener and closer offsets, link end and destination."""
    openers: list[int] = []
    position = last_link_end = 0
    while token := LABEL_SPECIAL_RE.search(line, position):
        position = token.end()
        # Link titles and targets were already consumed; their literal ticks
        # cannot open a span that hides links later on the line.
        if token[0].startswith("`"):
            code = INLINE_CODE_RE.match(line, token.start())
            if code is not None:
                position = code.end()
            continue
        if token[0] in ("[", "!["):
            openers.append(token.start())
            continue
        if token[0] != "]" or not openers:
            continue
        opener = openers.pop()
        is_image = line[opener] == "!"
        # An ordinary link cannot enclose another ordinary link.
        if not is_image and opener < last_link_end:
            continue
        destination = LINK_DESTINATION_RE.match(line, position)
        if destination is None:
            continue
        start = destination.end()
        if line[start : start + 1] == "<":
            angle = ANGLE_TARGET_RE.match(line, start)
            if angle is None:
                continue
            target, end = angle.group(1), angle.end()
        else:
            depth = 0
            end = len(line)
            for delimiter in BARE_TARGET_SPECIAL_RE.finditer(line, start):
                char = delimiter[0]
                if char.isspace() or (char == ")" and depth == 0):
                    end = delimiter.start()
                    break
                if char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
            if depth:
                continue
            target = line[start:end]

        tail = LINK_TAIL_RE.match(line, end)
        if tail is not None:
            position = tail.end()
            if not is_image:
                last_link_end = position
            yield opener, token.start(), position, ESCAPED_PUNCTUATION_RE.sub(r"\1", target)


def check(root: Path) -> list[str]:
    files = markdown_files(root)
    anchors_by_file: dict[Path, set[str]] = {}
    problems: list[str] = []

    for path in files:
        rel = path.relative_to(root)
        source_path = path.resolve()
        lines = logical_lines(path.read_text(encoding="utf-8"))
        for number, line in lines:
            for _, _, _, target in inline_links(line):
                if not target or target.startswith("//"):
                    continue
                if SCHEME_RE.match(target):
                    continue
                path_part, _, fragment = target.partition("#")
                if not path_part:
                    target_path = source_path
                else:
                    decoded = unquote(path_part)
                    if decoded.startswith("/"):
                        target_path = (root / decoded.lstrip("/")).resolve()
                    else:
                        target_path = (path.parent / decoded).resolve()
                    if not target_path.exists():
                        problems.append(
                            f"{rel}:{number}: missing relative target {path_part!r}"
                        )
                        continue
                if not fragment:
                    continue
                if target_path.suffix.lower() not in {".md", ".markdown"}:
                    continue
                anchors = anchors_by_file.get(target_path)
                if anchors is None:
                    target_lines = (
                        lines
                        if target_path == source_path
                        else logical_lines(target_path.read_text(encoding="utf-8"))
                    )
                    anchors = heading_anchors(target_lines)
                    anchors_by_file[target_path] = anchors
                anchor = unquote(fragment)
                if anchor not in anchors:
                    try:
                        shown = target_path.relative_to(root)
                    except ValueError:
                        shown = target_path
                    problems.append(
                        f"{rel}:{number}: missing anchor #{anchor} in {shown}"
                    )

    print(f"Checked {len(files)} Markdown files.")
    for problem in problems:
        print(problem, file=sys.stderr)
    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else ROOT
    problems = check(root)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
