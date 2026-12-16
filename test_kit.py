"""Offline checks for the reusable Markdown package."""

import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import export


class KitTests(unittest.TestCase):
    def test_exact_export_contents(self):
        names = {path.as_posix() for path in export.assets()}
        roles = ("plan", "execute", "replan", "review")
        expected = {f"agents/{role}.agent.md" for role in roles}
        expected.update(f"prompts/{role}.prompt.md" for role in roles)
        expected.update({
            "prompts/adapt.prompt.md",
            "skills/plan-execute-replan/SKILL.md",
            "skills/working-memory/SKILL.md",
            "skills/adapt-from-references/SKILL.md",
            "skills/reconcile-tables/SKILL.md",
            "skills/reconcile-tables/references/example.md",
        })
        self.assertEqual(names, expected)

    def test_reconciliation_example_travels_with_the_skill(self):
        skill = Path("skills/reconcile-tables")
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "kit"
            export.export(target, apply=True)
            entry = (target / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("](references/example.md)", entry)
            example = skill / "references/example.md"
            self.assertEqual((target / example).read_bytes(), export.read_asset(example).encode("utf-8"))

    def test_interactive_prompt_and_skill_export_without_private_brief(self):
        files = export.assets(["plan=catalog/describe"])
        for path in (Path("prompts/adapt.prompt.md"), Path("skills/adapt-from-references/SKILL.md")):
            self.assertEqual(files[path], (export.ROOT / path).read_text(encoding="utf-8"))
            self.assertNotIn("catalog/describe", files[path])
        self.assertFalse(any(path.parts[0] == "templates" for path in files))
        self.assertLessEqual(len(files[Path("prompts/adapt.prompt.md")].split()), 320)

    def test_profiles_match_canonical_prompts(self):
        files = export.assets()
        for role in export.ROLES:
            profile = files[Path("agents", f"{role}.agent.md")]
            _, header, body = profile.split("---", 2)
            fields = dict(line.split(": ", 1) for line in header.strip().splitlines())
            self.assertEqual(set(fields), {"name", "description", "tools"})
            tools = ["read", "search"]
            if role == "execute":
                tools.extend(["edit", "execute"])
            self.assertEqual(json.loads(fields["tools"]), tools)
            prompt = files[Path("prompts", f"{role}.prompt.md")]
            self.assertEqual(body.strip(), prompt.strip())
            self.assertLessEqual(len(prompt.split()), 320)

    def test_skill_names_and_triggers(self):
        for name in export.SKILLS:
            skill = export.assets()[Path("skills", name, "SKILL.md")]
            self.assertTrue(skill.startswith(f"---\nname: {name}\ndescription: Use "))
            self.assertEqual(skill.count("\n---\n"), 1)

    def test_lookup_is_local_to_selected_profiles(self):
        baseline = export.assets()
        bindings = ["plan=catalog/describe", "plan=catalog/describe", "replan=catalog/columns"]
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "kit"
            export.export(target, apply=True, lookups=bindings)
            for path, original in baseline.items():
                actual = (target / path).read_text(encoding="utf-8")
                if path.as_posix() in ("agents/plan.agent.md", "agents/replan.agent.md"):
                    header, body = actual.split("---", 2)[1:]
                    name = "catalog/describe" if path.name.startswith("plan.") else "catalog/columns"
                    fields = dict(line.split(": ", 1) for line in header.strip().splitlines())
                    self.assertEqual(json.loads(fields["tools"]), ["read", "search", name])
                    self.assertEqual(body, original.split("---", 2)[2])
                else:
                    self.assertEqual(actual, original)
        self.assertEqual(export.assets(), baseline)

    def test_invalid_lookup_fails_before_writing(self):
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "kit"
            for bad in ("plan=*", "plan=catalog/*", "all=catalog/schema", "plan=execute",
                        "review=catalog/", "execute=../lookup", "plan=a/b\nedit", "plan=a/b,c/d"):
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    export.export(target, apply=True, lookups=["execute=catalog/describe", bad])
                self.assertFalse(target.exists())

    def test_handoff_signals(self):
        vocabulary = {
            "plan": ("READY", "BLOCKED"),
            "execute": ("DONE", "CONTINUE", "REPLAN", "BLOCKED"),
            "replan": ("READY", "CONTINUE", "BLOCKED"),
            "review": ("ACCEPT", "REPAIR", "REPLAN", "BLOCKED"),
        }
        files = export.assets()
        for role, signals in vocabulary.items():
            text = files[Path("prompts", f"{role}.prompt.md")]
            for signal in signals:
                self.assertIn(signal, text)

    def test_preview_write_and_overwrite_refusal(self):
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "portable kit"
            preview = export.export(target)
            self.assertFalse(target.exists())
            self.assertEqual(preview, export.export(target, apply=True))
            for path, content in export.assets().items():
                self.assertEqual((target / path).read_text(encoding="utf-8"), content)
            with self.assertRaises(ValueError):
                export.export(target, apply=True)

    def test_reject_in_tree_export(self):
        with self.assertRaises(ValueError):
            export.export(export.ROOT / "nested")

    def test_missing_asset_leaves_no_partial_folder(self):
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "kit"
            with patch.object(export, "ROOT", Path(parent) / "no-source"):
                with self.assertRaises(FileNotFoundError):
                    export.export(target, apply=True)
            self.assertFalse(target.exists())

    def test_document_links_and_code_fences(self):
        docs = [export.ROOT / "README.md"]
        docs.extend(export.ROOT.glob("docs/*.md"))
        docs.extend(export.ROOT.glob("prompts/*.md"))
        docs.extend(export.ROOT.glob("skills/**/*.md"))
        for path in docs:
            content = path.read_text(encoding="utf-8")
            self.assertEqual(content.count("```") % 2, 0, path)
            for link in re.findall(r"\]\(([^)]+)\)", content):
                if not link.startswith(("https://", "#")):
                    dest = path.parent / link.split("#")[0]
                    self.assertTrue(dest.exists(), f"{path.name}: missing {link}")
