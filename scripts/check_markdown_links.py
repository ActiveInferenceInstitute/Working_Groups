#!/usr/bin/env python3
"""Check relative Markdown links and heading anchors without network access.

Every tracked Markdown file is scanned for inline links and images. Absolute
URLs (``http:``, ``https:``, ``mailto:`` and other URI schemes) are ignored;
relative paths must exist and Markdown fragment identifiers must match a
GitHub-style heading anchor in the target file.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", "node_modules", "output"}

FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")


def markdown_files(root: Path) -> list[Path]:
    files = []
    for path in root.rglob("*.md"):
        parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in parts):
            continue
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


def strip_inline_code(line: str, *, keep_text: bool) -> str:
    if keep_text:
        return INLINE_CODE_RE.sub(lambda m: m.group(2), line)
    return INLINE_CODE_RE.sub("", line)


def heading_anchors(lines: list[tuple[int, str]]) -> set[str]:
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    for _, line in lines:
        match = HEADING_RE.match(line)
        if not match:
            continue
        slug = slugify(strip_inline_code(match.group(2), keep_text=True))
        if not slug:
            continue
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


def slugify(heading: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*~]", "", text)
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def link_target(raw: str) -> str:
    target = raw.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")]
    return target.split()[0] if target else ""


def check(root: Path) -> list[str]:
    files = markdown_files(root)
    anchors_by_file: dict[Path, set[str]] = {}
    problems: list[str] = []

    for path in files:
        lines = logical_lines(path.read_text(encoding="utf-8"))
        anchors_by_file[path.resolve()] = heading_anchors(lines)

    for path in files:
        rel = path.relative_to(root)
        lines = logical_lines(path.read_text(encoding="utf-8"))
        for number, line in lines:
            visible = strip_inline_code(line, keep_text=False)
            for match in LINK_RE.finditer(visible):
                target = link_target(match.group(1))
                if not target or target.startswith("//"):
                    continue
                if SCHEME_RE.match(target):
                    continue
                path_part, _, fragment = target.partition("#")
                if not path_part:
                    target_path = path.resolve()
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
                    anchors = heading_anchors(
                        logical_lines(target_path.read_text(encoding="utf-8"))
                    )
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
