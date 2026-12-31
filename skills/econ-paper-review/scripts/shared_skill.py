#!/usr/bin/env python3
"""Keep the copy of the Research Kingdom Skill exact and write the economics agents from it.

python scripts/shared_skill.py take REPOSITORY [COMMIT]   copy the Skill as it was committed there and write the agents
python scripts/shared_skill.py agents [DIR]               write the agents, for example in ~/.claude/agents/econ-paper-review
python scripts/shared_skill.py check                      stop when a file of the copy or an agent differs
"""
import argparse
import hashlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT.parents[1]
COPY = ROOT / "research-kingdom"
RECORD = ROOT / "research-kingdom.json"
ECONOMICS = ROOT / "references" / "economics-roles.md"
EXAMPLES = ROOT / "references" / "role-examples.md"
SOURCE = "skills/research-kingdom"
ENTRY = "ENTRY.md"  # the SKILL.md of the copy, because a Skill folder may hold only one file of that name
HOME = "https://github.com/CPYMSU/research-kingdom"
START = ("Paths that begin with references/, assets/ or scripts/ lie in the folder research-kingdom of the econ-paper-review Skill. "
         "The pages on economics lie beside it in ../references/. The assignment names the folder. Otherwise it is "
         "${{CLAUDE_PLUGIN_ROOT}}/skills/econ-paper-review/research-kingdom, skills/econ-paper-review/research-kingdom in the repository, "
         "or econ-paper-review/research-kingdom under .claude/skills or ~/.claude/skills. {duty}\n\n")


def digest(data):
    """Return the SHA-256 of a text with line feeds, so that a Windows checkout gives the same answer."""
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def present():
    return {path.relative_to(COPY).as_posix(): path for path in COPY.rglob("*")
            if path.is_file() and "__pycache__" not in path.parts} if COPY.is_dir() else {}


def record():
    return json.loads(RECORD.read_text(encoding="utf-8")) if RECORD.is_file() else {"files": {}}


def take(repository, commit="HEAD"):
    """Replace the copy by the committed state of the Skill. Work that was not committed there never gets in."""
    def git(*words):
        return subprocess.run(["git", "-c", "core.autocrlf=false", "-C", str(repository), *words], check=True, capture_output=True).stdout
    commit = git("rev-parse", "--verify", f"{commit}^{{commit}}").decode().strip()
    with tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", f"{commit}:{SOURCE}"))) as archive:
        files = {member.name: archive.extractfile(member).read() for member in archive if member.isfile()}
    files[ENTRY] = files.pop("SKILL.md")
    version = re.search(r'^  version: "([0-9.]+)"$', files[ENTRY].decode("utf-8").replace("\r\n", "\n"), re.M)[1]
    old = present()
    foreign = sorted(old.keys() - record()["files"].keys())
    if foreign:
        raise ValueError(f"{COPY.name}/ holds files that never came from Research Kingdom: {', '.join(foreign[:5])}")
    for name in old.keys() - files.keys():
        old[name].unlink()
    for name, data in files.items():
        target = COPY / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    RECORD.write_text(json.dumps({
        "about": f"The folder research-kingdom is an exact copy. Its entry page SKILL.md is called {ENTRY} here. "
                 "scripts/shared_skill.py writes and checks the copy. Never edit it by hand.",
        "repository": HOME, "version": version, "commit": commit,
        "files": {name: digest(files[name]) for name in sorted(files)}}, indent=1) + "\n", encoding="utf-8", newline="\n")


def writer():
    """Load the program of the copied Skill that turns a role into an agent file."""
    spec = importlib.util.spec_from_file_location("research_kingdom_agents", COPY / "scripts" / "claude_agents.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def names():
    """Return the agent name of every current role. Names that this plugin has used before stay as they are."""
    people = json.loads((COPY / "references" / "personnel-registry.json").read_text(encoding="utf-8"))["roles"]
    return {person["agent_id"]: person["claude_alias"] if person.get("claude_alias") and not person.get("claude_alias_scope")
            else person["agent_id"].replace("_", "-")
            for person in people if person["repo"] == "research-kingdom" and person["status"] == "current"}


def agents():
    """Return every agent file of the plugin under its file name."""
    page = ECONOMICS.read_text(encoding="utf-8").replace("\r\n", "\n")
    parts = {title.strip(): body.strip() for title, body in re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", page, re.M | re.S)}
    examples = EXAMPLES.read_text(encoding="utf-8")
    everybody = parts.pop("Every role")
    wanted = names()
    if set(parts) != set(wanted.values()):
        raise ValueError("economics-roles.md and the roles do not match: " + ", ".join(sorted(set(parts) ^ set(wanted.values()))))
    program = writer()
    files = {}
    for role, name in wanted.items():
        example = f"\n\nAn invented example from economics stands at ../references/role-examples.md#{name}. Open it only after your own first reading." \
            if f"### {name}\n" in examples.replace("\r\n", "\n") else ""
        files[f"{name}.md"] = program.agent(COPY / "agents" / f"{role}.toml", name=name, skill="econ-paper-review", start=START,
                                            more=f"\n## What economics adds\n\n{everybody}\n\n{parts[name]}{example}\n")
    for path in sorted((ROOT / "agents").glob("*.md")):
        files[path.name] = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    return files


def write_agents(folder):
    folder.mkdir(parents=True, exist_ok=True)
    files = agents()
    stray = {path.name for path in folder.glob("*.md")} - set(files)
    if stray:
        raise ValueError(f"{folder} also holds {', '.join(sorted(stray))}. Name a folder that belongs to this Skill alone.")
    for name, text in files.items():
        (folder / name).write_text(text, encoding="utf-8", newline="\n")
    return len(files)


def check():
    """Name every difference between the copy, its record, the roles and the agents."""
    kept, found = record(), present()
    wrong = [f"missing in the copy: {name}" for name in sorted(kept["files"].keys() - found.keys())]
    wrong += [f"does not belong to the copy: {name}" for name in sorted(found.keys() - kept["files"].keys())]
    wrong += [f"changed in the copy: {name}" for name in sorted(kept["files"].keys() & found.keys())
              if digest(found[name].read_bytes()) != kept["files"][name]]
    if not kept["files"] or wrong:
        return wrong or ["there is no copy of Research Kingdom"]
    folder = PLUGIN / "agents"
    if (PLUGIN / ".claude-plugin" / "plugin.json").is_file():
        wanted = agents()
        now = {path.name: path.read_text(encoding="utf-8") for path in folder.glob("*.md")}
        wrong += [f"differs from its role: agents/{name}" for name in sorted(wanted.keys() | now.keys()) if wanted.get(name) != now.get(name)]
    return wrong


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    tasks = parser.add_subparsers(dest="task", required=True)
    one = tasks.add_parser("take", help="copy the Skill from a checkout of Research Kingdom")
    one.add_argument("repository", type=Path)
    one.add_argument("commit", nargs="?", default="HEAD")
    tasks.add_parser("agents", help="write the agents").add_argument("folder", type=Path, nargs="?", default=PLUGIN / "agents")
    tasks.add_parser("check", help="compare the copy and the agents with their sources")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        if args.task == "take":
            take(args.repository, args.commit)
        if args.task != "check":
            folder = args.folder.expanduser() if args.task == "agents" else PLUGIN / "agents"
            print(f"{write_agents(folder)} agents in {folder}")
        wrong = check()
    except subprocess.CalledProcessError as error:
        parser.error(error.stderr.decode("utf-8", "replace").strip())
    except (KeyError, OSError, ValueError) as error:
        parser.error(str(error))
    kept = record()
    print("\n".join(wrong) if wrong else f"Research Kingdom {kept['version']} at {kept['commit'][:7]}: {len(kept['files'])} files, exact copy")
    return int(bool(wrong))


if __name__ == "__main__":
    sys.exit(main())
