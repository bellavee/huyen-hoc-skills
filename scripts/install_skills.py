#!/usr/bin/env python3
"""
Cross-agent installer for huyen-hoc-skills.
Copies the 4 skills (tu-vi, bat-tu, kinh-dich, tarot) from .agents/skills/
into the native skills directory of Antigravity, Claude Code, Codex, Cursor,
OpenCode, or a custom directory, and updates script paths in SKILL.md accordingly.
"""
import argparse
import shutil
import sys
from pathlib import Path

SKILLS = ("tu-vi", "bat-tu", "kinh-dich", "tarot")
REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = REPO_ROOT / ".agents" / "skills"

TARGETS = {
    "antigravity": {
        "project": Path(".agents/skills"),
        "global": Path.home() / ".gemini" / "antigravity" / "skills",
    },
    "claude": {
        "project": Path(".claude/skills"),
        "global": Path.home() / ".claude" / "skills",
    },
    "codex": {
        "project": Path(".agents/skills"),
        "global": Path.home() / ".codex" / "skills",
    },
    "cursor": {
        "project": Path(".cursor/skills"),
        "global": Path.home() / ".cursor" / "skills",
    },
    "opencode": {
        "project": Path(".agents/skills"),
        "global": Path.home() / ".config" / "opencode" / "skills",
    },
}


def install_to(dest_base: Path, display_prefix: str) -> None:
    dest_base.mkdir(parents=True, exist_ok=True)
    for skill in SKILLS:
        src = SOURCE_DIR / skill
        dst = dest_base / skill
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)

        skill_md = dst / "SKILL.md"
        if skill_md.exists():
            text = skill_md.read_text(encoding="utf-8")
            old_prefix = f".agents/skills/{skill}/scripts/"
            new_prefix = f"{display_prefix}/{skill}/scripts/"
            if old_prefix != new_prefix:
                text = text.replace(old_prefix, new_prefix)
                skill_md.write_text(text, encoding="utf-8")

    print(f"[OK] Installed {len(SKILLS)} skills to: {dest_base}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install huyen-hoc-skills into your AI coding agent."
    )
    parser.add_argument(
        "--target",
        choices=list(TARGETS.keys()) + ["all"],
        required=True,
        help="Target AI agent platform (or 'all' for project-level .agents + .claude).",
    )
    parser.add_argument(
        "--scope",
        choices=["project", "global"],
        default="global",
        help="Install globally for the user or into a specific project (default: global).",
    )
    parser.add_argument(
        "--project-dir",
        type=Path,
        default=Path.cwd(),
        help="Target project directory when --scope project is used (default: current directory).",
    )
    args = parser.parse_args()

    if not SOURCE_DIR.exists():
        print(f"[ERROR] Source skills directory not found: {SOURCE_DIR}", file=sys.stderr)
        return 1

    if args.target == "all":
        selected = ["antigravity", "claude"] if args.scope == "project" else list(TARGETS.keys())
    else:
        selected = [args.target]

    seen: set[Path] = set()
    for target in selected:
        rel_or_abs = TARGETS[target][args.scope]
        if args.scope == "project":
            dest = (args.project_dir / rel_or_abs).resolve()
            display_prefix = rel_or_abs.as_posix()
        else:
            dest = rel_or_abs.resolve()
            display_prefix = dest.as_posix()

        if dest in seen:
            continue
        seen.add(dest)
        install_to(dest, display_prefix)

    print("Next step: ensure Python dependencies are installed via:")
    print(f"  pip install -r \"{REPO_ROOT / 'requirements.txt'}\"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
