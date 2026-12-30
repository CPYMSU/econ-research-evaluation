#!/usr/bin/env python3
"""Tests for the exact copy of Research Kingdom and for the agents that are written from it."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shared_skill as shared  # noqa: E402


def git(folder, *words):
    subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org", "-c", "core.autocrlf=false",
                    "-c", "commit.gpgsign=false", "-C", str(folder), *words], check=True, capture_output=True)


class Shipped(unittest.TestCase):
    """What this repository contains."""

    def test_the_copy_and_the_agents_match_their_sources(self):
        self.assertEqual(shared.check(), [])

    def test_the_versions_agree(self):
        kept = json.loads(shared.RECORD.read_text(encoding="utf-8"))["version"]
        entry = (shared.ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(f'based-on: "Research Kingdom {kept}"', entry)
        plugin = shared.PLUGIN / ".claude-plugin"
        if plugin.is_dir():
            version = json.loads((plugin / "plugin.json").read_text(encoding="utf-8"))["version"]
            self.assertEqual(version, json.loads((plugin / "marketplace.json").read_text(encoding="utf-8"))["plugins"][0]["version"])
            self.assertIn(f'version: "{version}"', entry)

    def test_the_folder_is_one_skill(self):
        self.assertEqual([path.relative_to(shared.ROOT).as_posix() for path in shared.ROOT.rglob("SKILL.md")], ["SKILL.md"])

    def test_every_agent_is_complete_and_its_paths_exist(self):
        own = {path.name for path in (shared.ROOT / "agents").glob("*.md")}
        files = shared.agents()
        self.assertEqual(len(files), len(shared.names()) + len(own))
        for name, text in files.items():
            with self.subTest(name):
                head = text.split("---\n")[1]
                self.assertIn(f"name: {name[:-3]}\n", head)
                self.assertIn("omitClaudeMd: true\n", head)
                self.assertLessEqual(len(re.search(r"^description: (.+)$", head, re.M)[1]), 1024)
                base = shared.ROOT if name in own else shared.COPY
                body = text.split("---\n", 2)[2].split("\n\n", 1)[1]
                for path in re.findall(r"(?<![\w/-])((?:\.\./)?(?:references|assets|scripts|templates|research-kingdom)/[\w./-]*\w\.(?:md|json|py|toml|csv))", body):
                    self.assertTrue((base / path).is_file(), path)

    def test_the_reader_stays_with_the_text_and_few_roles_write(self):
        tools = {name: re.search(r"^tools: (.+)$", text, re.M)[1] for name, text in shared.agents().items()}
        self.assertEqual(tools["independent-reader.md"], "Read, Grep, Glob")
        self.assertEqual({name for name, listed in tools.items() if "Write" in listed}, {"narrative-writer.md", "statement-auditor.md"})


class Moves(unittest.TestCase):
    """What the program does in a new plugin folder beside a small repository."""

    def setUp(self):
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder, ignore_errors=True)
        self.plugin = self.folder / "plugin"
        self.skill = self.plugin / "skills" / "econ-paper-review"
        quiet = shutil.ignore_patterns("__pycache__")
        for part in ("agents", "references", "scripts", "research-kingdom"):
            shutil.copytree(shared.ROOT / part, self.skill / part, ignore=quiet)
        shutil.copy(shared.RECORD, self.skill)
        (self.plugin / ".claude-plugin").mkdir()
        (self.plugin / ".claude-plugin" / "plugin.json").write_text("{}", encoding="utf-8")
        self.source = self.folder / "source"
        shutil.copytree(shared.COPY, self.source / "skills" / "research-kingdom", ignore=quiet)
        (self.source / "skills" / "research-kingdom" / shared.ENTRY).rename(self.source / "skills" / "research-kingdom" / "SKILL.md")
        git(self.folder, "init", "-q", str(self.source))
        git(self.source, "add", "-A")
        git(self.source, "commit", "-q", "-m", "first")

    def run_program(self, *words):
        done = subprocess.run([sys.executable, "-X", "utf8", "-B", str(self.skill / "scripts" / "shared_skill.py"), *map(str, words)],
                              capture_output=True, text=True, encoding="utf-8")
        return done.returncode, done.stdout + done.stderr

    def test_differences_are_named_and_a_new_copy_repairs_them(self):
        self.assertEqual(self.run_program("agents")[0], 0)
        copy = self.skill / "research-kingdom"
        (copy / "references" / "ruler.md").write_text("changed", encoding="utf-8")
        (copy / "references" / "benchmark.md").unlink()
        (self.plugin / "agents" / "creative-core.md").write_text("changed", encoding="utf-8")
        code, text = self.run_program("check")
        self.assertEqual(code, 1)
        self.assertIn("changed in the copy: references/ruler.md", text)
        self.assertIn("missing in the copy: references/benchmark.md", text)
        code, text = self.run_program("take", self.source)
        self.assertEqual(code, 0, text)
        (self.plugin / "agents" / "creative-core.md").write_text("changed", encoding="utf-8")
        self.assertIn("differs from its role: agents/creative-core.md", self.run_program("check")[1])

    def test_unfinished_work_stays_out_and_removed_pages_go(self):
        page = self.source / "skills" / "research-kingdom" / "references" / "ruler.md"
        page.write_text("unfinished", encoding="utf-8")
        self.assertEqual(self.run_program("take", self.source)[0], 0)
        self.assertNotEqual((self.skill / "research-kingdom" / "references" / "ruler.md").read_text(encoding="utf-8"), "unfinished")
        page.unlink()
        git(self.source, "commit", "-q", "-a", "-m", "second")
        self.assertEqual(self.run_program("take", self.source)[0], 0)
        self.assertFalse((self.skill / "research-kingdom" / "references" / "ruler.md").exists())

    def test_files_of_somebody_else_are_never_removed(self):
        note = self.skill / "research-kingdom" / "my-notes.md"
        note.write_text("mine", encoding="utf-8")
        code, text = self.run_program("take", self.source)
        self.assertEqual(code, 2)
        self.assertIn("my-notes.md", text)
        self.assertEqual(note.read_text(encoding="utf-8"), "mine")
        note.unlink()
        others = self.folder / "agents"
        others.mkdir()
        (others / "somebody.md").write_text("mine", encoding="utf-8")
        code, text = self.run_program("agents", others)
        self.assertEqual(code, 2)
        self.assertEqual([path.name for path in others.iterdir()], ["somebody.md"])


if __name__ == "__main__":
    unittest.main()
