import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.check_markdown_links import check


class MarkdownLinkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "--quiet")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True)

    def write_file(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_checks_tracked_working_tree_docs_but_not_scratch_or_exclusions(self):
        tracked = "docs/current\nnotes.MARKDOWN"
        excluded = (
            "docs/archive/old.md",
            "docs/.venv/library.md",
            "docs/node_modules/vendor.md",
            "docs/output/generated.md",
        )
        self.write_file(tracked, "# Current notes\n")
        for name in (*excluded, "docs/scratch.md"):
            self.write_file(name, "[Ignored](invalid.md)\n")
        self.git("add", "--force", "--", tracked, *excluded)
        self.write_file(tracked, "[New edit](missing.md)\n")

        self.assertEqual(
            check(self.root),
            [f"{tracked}:1: missing relative target 'missing.md'"],
        )

    def test_checks_complete_destinations_with_parentheses_and_titles(self):
        self.write_file(
            "README.md",
            '# [Nested](nested(one(two)).md#topic "title with )") heading\n'
            "[Heading](#nested-heading)\n"
            "[Angle](<angle ) name.md#topic> 'another ) title')\n"
            r"[Escaped](escaped\).md#topic)" "\n"
            "[Broken](missing(one(two)).md)\n"
            "[Unbalanced](unclosed(one) [Following](also-missing.md)\n",
        )
        targets = ("nested(one(two)).md", "angle ) name.md", "escaped).md")
        for target in targets:
            self.write_file(target, "# Topic\n")
        self.git("add", "--", "README.md", *targets)

        self.assertEqual(
            check(self.root),
            [
                "README.md:5: missing relative target 'missing(one(two)).md'",
                "README.md:6: missing relative target 'also-missing.md'",
            ],
        )

    def test_checks_balanced_labels_and_both_badge_destinations(self):
        self.write_file(
            "README.md",
            "# [![Build](badge.svg)](details.md) status\n"
            "[Heading](#build-status)\n"
            "[![Badge](missing.svg)](missing-page.md)\n"
            "[A [nested [label]]](missing-balanced.md)\n"
            "[Outer [inner](details.md)](ignored-outer.md)\n",
        )
        self.write_file("badge.svg", "<svg/>")
        self.write_file("details.md", "# Details\n")
        self.git("add", "--", "README.md", "badge.svg", "details.md")

        self.assertEqual(
            check(self.root),
            [
                "README.md:3: missing relative target 'missing.svg'",
                "README.md:3: missing relative target 'missing-page.md'",
                "README.md:4: missing relative target 'missing-balanced.md'",
            ],
        )

    def test_literal_heading_code_and_escaped_backticks(self):
        self.write_file(
            "README.md",
            "# `[A [B]](C)`\n"
            "[Heading](#a-bc)\n"
            r"\`literal`[link](missing.md)" "\n"
            r"\``[x](inside-code.md)`" "\n",
        )
        self.git("add", "--", "README.md")
        self.assertEqual(check(self.root), ["README.md:3: missing relative target 'missing.md'"])

    def test_ticks_in_link_titles_cannot_mask_badge_targets(self):
        self.write_file(
            "README.md",
            r'[A](https://example.test "a\`b`") [![B](missing.svg)](missing.md) \``code`',
        )
        self.git("add", "--", "README.md")
        self.assertEqual(
            check(self.root),
            [
                "README.md:1: missing relative target 'missing.svg'",
                "README.md:1: missing relative target 'missing.md'",
            ],
        )

    def test_respects_escaped_label_delimiters(self):
        self.write_file(
            "README.md",
            r"\[Not a link](ignored-opener.md)" "\n"
            r"[Label \](ignored-closer.md) tail](missing.md)" "\n"
            r"[Literal \[ opener](missing-after-literal-bracket.md)" "\n"
            r"\\[Active opener](missing-after-backslash.md)" "\n",
        )
        self.git("add", "--", "README.md")

        self.assertEqual(
            check(self.root),
            [
                "README.md:2: missing relative target 'missing.md'",
                "README.md:3: missing relative target 'missing-after-literal-bracket.md'",
                "README.md:4: missing relative target 'missing-after-backslash.md'",
            ],
        )
