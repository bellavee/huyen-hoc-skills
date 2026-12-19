# Huyền Học Skills Suite (Tử Vi · Bát Tự · Kinh Dịch · Tarot)

Bộ 4 **AI Agent Skills** thực chiến cho các bộ môn Huyền học & Chiêm tinh Đông – Tây, chạy hoàn toàn bằng **Python engine tính toán chính xác** (không bịa sao, không bịa lá bài, chuẩn Tiết Khí thiên văn và phái Tử Vi Việt Nam).

Thiết kế theo chuẩn mở đa nền tảng: hoạt động ngay lập tức với **Antigravity, Claude Code, OpenAI Codex, Cursor, OpenCode** và tự động hướng dẫn AI Agent tự cài đặt/chuyển đổi sang môi trường của nó mà người dùng không cần copy tay.

---

## 1. Danh sách 4 Skills

| Skill | Thư mục | Engine & Tính năng chính |
| :--- | :--- | :--- |
| **Tử Vi Đẩu Số** | `tu-vi` | Engine `py-iztro` (`SylarLong/iztro`) kết hợp **phái Việt Nam** (`--school vn`): 100+ sao, độ sáng Miếu/Vượng/Đắc/Hãm chuẩn VN, Hỏa/Linh theo Âm Dương Nam Nữ, Tuần/Triệt, Bản Mệnh Nạp Âm, 4 Vòng Sao (Trường Sinh, Bác Sĩ, Thái Tuế, Tướng Tinh), Tứ Hóa, Đại Hạn & Lưu Niên. |
| **Bát Tự (Tứ Trụ / BaZi)** | `bat-tu` | Engine `6tail/lunar-python` chuẩn Tiết Khí thiên văn tới từng giây: 4 Trụ, Thập Thần, Tàng Can, Nạp Âm, 12 Trường Sinh, Thai Nguyên, Mệnh/Thân Cung, Tuần Không, Thần Sát, tuổi khởi Đại Vận chính xác và Lưu Niên. |
| **Kinh Dịch & Lục Hào** | `kinh-dich` | Gieo 3 đồng xu (dùng `secrets`), nhập 6 hào tay, hoặc **Mai Hoa Dịch Số**. Tính trọn bộ **Lục Hào Bốc Phệ**: Nguyệt Kiến, Nhật Thần, Tuần Không (`lunar-python`), Bát Cung Kinh Phòng, Thế/Ứng, Nạp Giáp, Lục Thân, Lục Thú, Phục Thần, Quẻ Hỗ, Quẻ Biến và Thể–Dụng. |
| **Tarot (Rider-Waite-Smith)** | `tarot` | Bộ 78 lá chuẩn Rider-Waite-Smith (Xuôi/Ngược) dùng `secrets.SystemRandom`. Hỗ trợ 6 trải bài sẵn (`1`, `3`, `love`, `career`, `decision`, `celtic`) hoặc rút số lá tùy chỉnh (`--count N`). |

---

## 2. Cài Đặt Nhanh

### Cách 1: Nhờ AI Agent tự cài giúp bạn (Khuyên dùng)
Chỉ cần gửi link repo này cho **Claude Code / Codex / Antigravity / Cursor** và nhắn:
> *"Clone repo này và cài bộ skill huyền học vào môi trường của bạn giúp mình."*

Nhờ có sẵn `AGENTS.md`, `CLAUDE.md` và `scripts/install_skills.py`, AI Agent sẽ **tự động** cài thư viện Python, copy 4 skill vào đúng thư mục gốc của nó (`.claude/skills/`, `.agents/skills/`, `.cursor/skills/`, `~/.codex/skills/`, v.v.) và tự chỉnh đường dẫn script.

### Cách 2: Cài thủ công qua dòng lệnh

1. **Clone repo & cài thư viện Python** (yêu cầu Python 3.9+):
   ```bash
   git clone https://github.com/bellavee/huyen-hoc-skills.git
   cd huyen-hoc-skills
   pip install -r requirements.txt
   ```

2. **Chạy script cài đặt cho Agent bạn đang dùng**:
   ```bash
   # Cài global cho Claude Code (~/.claude/skills)
   python scripts/install_skills.py --target claude --scope global

   # Cài global cho OpenAI Codex (~/.codex/skills)
   python scripts/install_skills.py --target codex --scope global

   # Cài global cho Antigravity (~/.gemini/antigravity/skills)
   python scripts/install_skills.py --target antigravity --scope global

   # Cài global cho Cursor (~/.cursor/skills)
   python scripts/install_skills.py --target cursor --scope global

   # Hoặc cài vào một project cụ thể
   python scripts/install_skills.py --target claude --scope project --project-dir /path/to/your-project
   ```

> **Mở trực tiếp repo này**: Repo đã để sẵn cả `.agents/skills/` (Antigravity, Codex, OpenCode) và `.claude/skills/` (Claude Code), nên bạn chỉ cần mở thư mục repo bằng IDE/Agent là dùng được ngay lập tức.

---

## 3. Ví Dụ Chạy Script Trực Tiếp

```bash
# 1. Lập lá số Tử Vi (Dương lịch, phái Việt Nam)
python .agents/skills/tu-vi/scripts/calc_tuvi.py --solar-date 1995-08-15 --time 09:30 --gender nu

# 2. Lập lá số Bát Tự (Tứ Trụ)
python .agents/skills/bat-tu/scripts/calc_bazi.py --date 1995-08-15 --time 09:30 --gender nu

# 3. Gieo quẻ Kinh Dịch – Lục Hào (3 đồng xu)
python .agents/skills/kinh-dich/scripts/cast_iching.py --method coins --question "Chuyển việc năm nay có thuận không?"

# 4. Rút bài Tarot (trải bài 3 lá)
python .agents/skills/tarot/scripts/draw_tarot.py --spread 3 --question "Năng lượng công việc tháng này?"
```

---

## 4. Cấu Trúc Thư Mục

```text
huyen-hoc-skills/
├── .agents/skills/          # Nguồn chuẩn (Antigravity, Codex, OpenCode)
│   ├── tu-vi/               # SKILL.md + references/ + scripts/calc_tuvi.py
│   ├── bat-tu/              # SKILL.md + references/ + scripts/calc_bazi.py
│   ├── kinh-dich/           # SKILL.md + references/ + scripts/cast_iching.py
│   └── tarot/               # SKILL.md + references/ + scripts/draw_tarot.py
├── .claude/skills/          # Bản đồng bộ sẵn cho Claude Code
├── scripts/
│   └── install_skills.py    # Trình cài đặt tự động đa nền tảng AI Agent
├── AGENTS.md                # Hướng dẫn vận hành & tự động cài đặt cho mọi AI Agent
├── CLAUDE.md                # Entrypoint dành riêng cho Claude Code
├── requirements.txt         # lunar-python, py-iztro
└── README.md
```

---

## 5. Nguồn Tham Chiếu & Credits

Bộ skill này đứng trên vai các thư viện mã nguồn mở và hệ thống lý số cổ điển sau:

- **[SylarLong/iztro](https://github.com/SylarLong/iztro)** & **[py-iztro](https://pypi.org/project/py-iztro/)**: Engine lập lá số Tử Vi Đẩu Số (Zi Wei Dou Shu) mã nguồn mở.
- **[6tail/lunar-python](https://github.com/6tail/lunar-python)**: Engine lịch Âm – Dương, Tiết Khí thiên văn, Bát Tự Tứ Trụ và Can Chi chuẩn xác tới từng giây.
- **Bảng độ sáng sao Tử Vi phái Việt Nam**: Tham chiếu đối chiếu bảng Miếu – Vượng – Đắc – Hãm 14 Chính Tinh và Sát Tinh từ [amlichvietnam.vn](https://amlichvietnam.vn) và [hocvienlyso.org](https://hocvienlyso.org), cùng quy tắc an Hỏa Tinh / Linh Tinh & Tuần / Triệt theo Tử Vi cổ truyền Việt Nam.
- **Kinh Dịch & Lục Hào**: Áp dụng hệ thống Bát Cung Kinh Phòng (*Jing Fang*), Nạp Giáp, Lục Thân, Lục Thú, Phục Thần, Mai Hoa Dịch Số (*Thiệu Khang Tiết*) và quy tắc luận Hào Động của Chu Hy (*Dịch Học Khải Mông*).
- **Tarot**: Hệ thống 78 lá chuẩn **Rider-Waite-Smith** (Arthur Edward Waite & Pamela Colman Smith).

---

## 6. Lưu Ý Miễn Trừ Trách Nhiệm
Các kết quả luận giải mang tính chất tham khảo, chiêm nghiệm và hỗ trợ góc nhìn ra quyết định — không thay thế tư vấn chuyên môn về y tế, pháp lý hay tài chính.
