"""Build a portable Markdown kit. Preview by default. No task input or network access."""

import argparse
import json
from pathlib import Path
import re
import stat
import sys


ROOT = Path(__file__).resolve().parent
ROLES = {
    "plan": "Plan a bounded task and produce a short, verifiable handoff.",
    "execute": "Implement the request and verify each criterion against evidence.",
    "replan": "Revise a strategy after a contradiction while preserving verified work.",
    "review": "Check a candidate result independently against the original request.",
}
SKILLS = ("plan-execute-replan", "working-memory", "adapt-from-references", "reconcile-tables")
SKILL_REFERENCES = (Path("skills/reconcile-tables/references/example.md"),)


def read_asset(relative):
    path = ROOT
    for part in relative.parts:
        path = path / part
        info = path.lstat()
        flags = getattr(info, "st_file_attributes", 0)
        if stat.S_ISLNK(info.st_mode) or flags & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0):
            raise ValueError(f"Refusing a linked source: {relative}")
    if not stat.S_ISREG(info.st_mode):
        raise ValueError(f"Expected a regular file: {relative}")
    return path.read_text(encoding="utf-8")


def lookup_tools(bindings):
    """Map each role to explicitly named tools. Permissions are enforced by the host."""
    tools = {role: [] for role in ROLES}
    for binding in bindings:
        role, _, name = binding.partition("=")
        if role not in ROLES or not re.fullmatch(r"[\w.-]+/[\w.-]+", name, re.ASCII):
            raise ValueError("Expected ROLE=server/tool with a known role and one exact tool ID.")
        if any(part in (".", "..") for part in name.split("/")):
            raise ValueError("Expected a named server and tool.")
        if name not in tools[role]:
            tools[role].append(name)
    return tools


def assets(lookups=()):
    extra = lookup_tools(lookups)
    interactive = Path("prompts", "adapt.prompt.md")
    result = {interactive: read_asset(interactive)}
    for role, description in ROLES.items():
        body = read_asset(Path("prompts", f"{role}.md"))
        result[Path("prompts", f"{role}.prompt.md")] = body
        tools = ["read", "search"]
        if role == "execute":
            tools += ["edit", "execute"]
        tools.extend(extra[role])
        header = (
            f"---\nname: {role.title()}\ndescription: {description}\n"
            f"tools: {json.dumps(tools)}\n---\n\n"
        )
        result[Path("agents", f"{role}.agent.md")] = header + body
    for skill in SKILLS:
        relative = Path("skills", skill, "SKILL.md")
        result[relative] = read_asset(relative)
    for relative in SKILL_REFERENCES:
        result[relative] = read_asset(relative)
    return result


def export(target, apply=False, lookups=()):
    target = Path(target)
    if target.is_symlink() or target.exists() or not target.parent.is_dir():
        raise ValueError("Choose a new folder with an existing parent directory.")
    target = target.resolve()
    if target.is_relative_to(ROOT):
        raise ValueError("Choose a location outside this checkout.")
    files = assets(lookups)
    if apply:
        target.mkdir()
        for relative, content in files.items():
            dest = target / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
    return list(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--apply", action="store_true", help="Write the reviewed kit to a new folder")
    parser.add_argument(
        "--lookup", action="append", default=[], metavar="ROLE=server/tool",
        help="Add an approved read-only tool to one profile. Repeat for other roles or tools.",
    )
    args = parser.parse_args()
    try:
        paths = export(args.target, args.apply, args.lookup)
    except (OSError, ValueError) as error:
        print(f"Stopped: {error}", file=sys.stderr)
        return 1
    for path in paths:
        print(path.as_posix())
    for binding in args.lookup:
        print(f"Requested lookup: {binding}")
    print("Created." if args.apply else "Preview only. Repeat with --apply to write.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
