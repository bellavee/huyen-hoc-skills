# CLAUDE.md

This repository follows the shared agent specification in [AGENTS.md](./AGENTS.md). Read and follow `AGENTS.md` for all skill routing, execution rules, and cross-agent setup instructions.

## Claude Code Quick Notes

- All 4 skills (`tu-vi`, `bat-tu`, `kinh-dich`, `tarot`) are pre-mirrored under `.claude/skills/` so Claude Code discovers them immediately when opening this repository.
- If the user asks you to install these skills globally for Claude Code (`~/.claude/skills/`) or into another project's `.claude/skills/`, run automatically:
  ```bash
  pip install -r requirements.txt
  python scripts/install_skills.py --target claude --scope global
  ```
  (Or use `--scope project --project-dir <path>` for a specific project.)
- Always run the Python scripts in each skill's `scripts/` directory instead of calculating charts or drawing cards by hand.
