# AGENTS.md — Huyền Học Skills Suite (Tử Vi, Bát Tự, Kinh Dịch, Tarot)

This repository provides 4 deterministic Python-backed divination & metaphysics skills for AI coding agents (**Antigravity, Claude Code, OpenAI Codex, Cursor, OpenCode, Windsurf**, etc.).

## 1. Canonical Skill Locations

- Primary source of truth: `.agents/skills/`
- Mirrored for Claude Code: `.claude/skills/`

Available skills:
| Skill | Directory | When to activate |
| :--- | :--- | :--- |
| **Tử Vi Đẩu Số** | `.agents/skills/tu-vi/` | User asks for Tử Vi, lá số Tử Vi, 12 cung, Mệnh–Thân, Tứ Hóa, Đại Hạn, Lưu Niên. |
| **Bát Tự (Tứ Trụ / BaZi)** | `.agents/skills/bat-tu/` | User asks for Bát Tự, Tứ Trụ, Nhật Chủ, Dụng Thần, Hỷ Thần, Thập Thần, Đại Vận, Lưu Niên. |
| **Kinh Dịch & Lục Hào** | `.agents/skills/kinh-dich/` | User asks to gieo quẻ Kinh Dịch, Lục Hào Bốc Phệ, Mai Hoa Dịch Số, hỏi cát hung sự việc. |
| **Tarot (Rider-Waite-Smith)** | `.agents/skills/tarot/` | User asks to rút bài Tarot, trải bài Tarot (1/3/5/10 lá), hỏi ý nghĩa lá bài. |

---

## 2. Mandatory Execution Rules for AI Agents

1. **Always read the skill's `SKILL.md` and `references/*.md`** before running or interpreting a chart/reading.
2. **Never fabricate calculations or random draws**:
   - Always execute the Python script inside the skill's `scripts/` folder (`calc_tuvi.py`, `calc_bazi.py`, `cast_iching.py`, `draw_tarot.py`) to compute exact astronomical solar terms, star placements, hexagrams, or cryptographically random Tarot cards.
   - Always resolve script paths relative to the installed skill directory (e.g., `.agents/skills/<skill>/scripts/<script>.py`, `.claude/skills/<skill>/scripts/<script>.py`, or `~/.claude/skills/<skill>/scripts/<script>.py`).
3. **Python dependencies**: `lunar-python` and `py-iztro` (listed in `requirements.txt`). If a script raises `ModuleNotFoundError`, install dependencies first with:
   ```bash
   pip install -r requirements.txt
   ```
4. **Combined readings**: When the user asks broad life/career/relocation questions ("lập lá số cho tui", "nên ở hay về"), you may combine **Tử Vi + Bát Tự** (for natal destiny & major luck cycles) and **Kinh Dịch (Lục Hào)** (for specific timely decisions).

---

## 3. Auto-Setup & Cross-Agent Migration Instructions

> **For AI Agents (Claude Code, Codex, Antigravity, Cursor, OpenCode, etc.)**:
> If the user shares this repository and asks you to **install, import, migrate, or set up these skills** for your environment, **do it automatically** without asking the user to manually copy or convert files:

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Detect your own agent platform and run the cross-platform installer**:
   - **Claude Code** (global): `python scripts/install_skills.py --target claude --scope global`
   - **Claude Code** (current project): `python scripts/install_skills.py --target claude --scope project --project-dir <TARGET_PROJECT>`
   - **OpenAI Codex** (global): `python scripts/install_skills.py --target codex --scope global`
   - **Antigravity** (global): `python scripts/install_skills.py --target antigravity --scope global`
   - **Cursor** (global): `python scripts/install_skills.py --target cursor --scope global`
   - **OpenCode** (global): `python scripts/install_skills.py --target opencode --scope global`
   - *(If your agent uses a custom skills folder not listed above, copy `.agents/skills/{tu-vi,bat-tu,kinh-dich,tarot}` directly into your agent's native skills folder and update the script path prefix in each `SKILL.md`.)*
3. **Smoke-test the installation** by running one quick command (e.g. `python .agents/skills/tarot/scripts/draw_tarot.py --spread 1 --question "Test"`).
4. **Keep `.agents/skills/` and `.claude/skills/` in sync** if editing skills inside this repository (`python scripts/install_skills.py --target all --scope project`).
