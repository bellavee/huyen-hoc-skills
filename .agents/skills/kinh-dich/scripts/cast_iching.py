#!/usr/bin/env python3
"""
I Ching (Kinh Dich) & Full Liu Yao (Luc Hao Boc Phe) Caster.
Supports:
- Three-coin method (Lao Am=6, Thieu Duong=7, Thieu Am=8, Lao Duong=9)
- Manual lines input (--lines 7,8,9,7,6,8)
- Mai Hoa Dich So (--method maihoa [--nums A B])
Full Liu Yao features:
- Date/Month GanZhi (Nguyet Kien, Nhat Than) & Tuan Khong via 6tail/lunar-python
- Jing Fang 8 Palaces (Bat Cung), The/Ung positions, Na Jia (Nap Giap) Earthly Branches
- Six Relations (Luc Than) for primary & changing lines, Hidden Spirits (Phuc Than)
- Six Beasts (Luc Thu) by Day Stem
- Primary (Ban Quai), Nuclear (Ho Quai), Relating (Chi Quai), and Mai Hoa The/Dung
"""
import argparse
import datetime
import json
import secrets
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from lunar_python import Solar

CN_TO_VI_STEM = {
    "甲": "Giáp", "乙": "Ất", "丙": "Bính", "丁": "Đinh", "戊": "Mậu",
    "己": "Kỷ", "庚": "Canh", "辛": "Tân", "壬": "Nhâm", "癸": "Quý",
}
CN_TO_VI_BRANCH = {
    "子": "Tý", "丑": "Sửu", "寅": "Dần", "卯": "Mão", "辰": "Thìn", "巳": "Tỵ",
    "午": "Ngọ", "未": "Mùi", "申": "Thân", "酉": "Dậu", "戌": "Tuất", "亥": "Hợi",
}

TRIGRAMS = {
    (1, 1, 1): {"num": 1, "name": "Càn", "symbol": "☰", "nature": "Thiên (Trời)", "element": "Kim"},
    (1, 1, 0): {"num": 2, "name": "Đoài", "symbol": "☱", "nature": "Trạch (Đầm)", "element": "Kim"},
    (1, 0, 1): {"num": 3, "name": "Ly", "symbol": "☲", "nature": "Hỏa (Lửa)", "element": "Hỏa"},
    (1, 0, 0): {"num": 4, "name": "Chấn", "symbol": "☳", "nature": "Lôi (Sấm)", "element": "Mộc"},
    (0, 1, 1): {"num": 5, "name": "Tốn", "symbol": "☴", "nature": "Phong (Gió)", "element": "Mộc"},
    (0, 1, 0): {"num": 6, "name": "Khảm", "symbol": "☵", "nature": "Thủy (Nước)", "element": "Thủy"},
    (0, 0, 1): {"num": 7, "name": "Cấn", "symbol": "☶", "nature": "Sơn (Núi)", "element": "Thổ"},
    (0, 0, 0): {"num": 8, "name": "Khôn", "symbol": "☷", "nature": "Địa (Đất)", "element": "Thổ"},
}
NUM_TO_TRIGRAM_BITS = {v["num"]: k for k, v in TRIGRAMS.items()}

BRANCH_ELEMENT = {
    "Tý": "Thủy", "Sửu": "Thổ", "Dần": "Mộc", "Mão": "Mộc", "Thìn": "Thổ", "Tỵ": "Hỏa",
    "Ngọ": "Hỏa", "Mùi": "Thổ", "Thân": "Kim", "Dậu": "Kim", "Tuất": "Thổ", "Hợi": "Thủy",
}
ELEMENT_ORDER = ["Mộc", "Hỏa", "Thổ", "Kim", "Thủy"]

# Na Jia (Nap Giap) Earthly Branches for Lower (lines 1-3) and Upper (lines 4-6) trigrams
NAJIA_LOWER = {
    "Càn":  ["Tý", "Dần", "Thìn"],
    "Khảm": ["Dần", "Thìn", "Ngọ"],
    "Cấn":  ["Thìn", "Ngọ", "Thân"],
    "Chấn": ["Tý", "Dần", "Thìn"],
    "Tốn":  ["Sửu", "Hợi", "Dậu"],
    "Ly":   ["Mão", "Sửu", "Hợi"],
    "Khôn": ["Mùi", "Tỵ", "Mão"],
    "Đoài": ["Tỵ", "Mão", "Sửu"],
}
NAJIA_UPPER = {
    "Càn":  ["Ngọ", "Thân", "Tuất"],
    "Khảm": ["Thân", "Tuất", "Tý"],
    "Cấn":  ["Tuất", "Tý", "Dần"],
    "Chấn": ["Ngọ", "Thân", "Tuất"],
    "Tốn":  ["Mùi", "Tỵ", "Mão"],
    "Ly":   ["Dậu", "Mùi", "Tỵ"],
    "Khôn": ["Sửu", "Hợi", "Dậu"],
    "Đoài": ["Hợi", "Dậu", "Mùi"],
}

SIX_BEASTS = ["Thanh Long", "Chu Tước", "Câu Trần", "Đằng Xà", "Bạch Hổ", "Huyền Vũ"]
BEAST_START = {
    "Giáp": 0, "Ất": 0, "Bính": 1, "Đinh": 1, "Mậu": 2,
    "Kỷ": 3, "Canh": 4, "Tân": 4, "Nhâm": 5, "Quý": 5,
}

HEXAGRAMS = {
    ("Càn", "Càn"): (1, "Thuần Càn", "Cương kiện, sáng tạo, tự cường bất tức, đại thông"),
    ("Khôn", "Khôn"): (2, "Thuần Khôn", "Nhu thuận, bao dung, hậu đức tải vật, theo lẽ chính mà thành"),
    ("Chấn", "Khảm"): (3, "Thủy Lôi Truân", "Gian nan buổi đầu, tích lũy lực lượng, chớ vội tiến"),
    ("Khảm", "Cấn"): (4, "Sơn Thủy Mông", "Mơ hồ chưa sáng, cần học hỏi, khai mở trí tuệ"),
    ("Càn", "Khảm"): (5, "Thủy Thiên Nhu", "Chờ thời đúng lúc, nuôi dưỡng thực lực, giữ lòng thành"),
    ("Khảm", "Càn"): (6, "Thiên Thủy Tụng", "Tranh chấp kiện tụng, nên hòa giải sớm, tránh đi tới cùng"),
    ("Khảm", "Khôn"): (7, "Địa Thủy Sư", "Quân đội, kỷ luật, cần người dẫn dắt chính trực và đồng lòng"),
    ("Khôn", "Khảm"): (8, "Thủy Địa Tỷ", "Thân thiện, đoàn kết, hợp tác chân thành nhưng chớ chậm trễ"),
    ("Càn", "Tốn"): (9, "Phong Thiên Tiểu Súc", "Tích lũy nhỏ, tiến từng bước chậm mà chắc, chưa phải lúc làm lớn"),
    ("Đoài", "Càn"): (10, "Thiên Trạch Lý", "Bước đi thận trọng, giữ lễ nghĩa và chừng mực trước nguy cơ"),
    ("Càn", "Khôn"): (11, "Địa Thiên Thái", "Âm dương giao hòa, hanh thông, thịnh vượng, thuận lợi"),
    ("Khôn", "Càn"): (12, "Thiên Địa Bĩ", "Bế tắc, không giao thông, nên thu mình giữ đức chờ thời xoay"),
    ("Ly", "Càn"): (13, "Thiên Hỏa Đồng Nhân", "Đồng tâm hiệp lực, công tâm kết nối người cùng chí hướng"),
    ("Càn", "Ly"): (14, "Hỏa Thiên Đại Hữu", "Phú quý thịnh đạt, thu hoạch lớn, cần khiêm nhường giữ phúc"),
    ("Cấn", "Khôn"): (15, "Địa Sơn Khiêm", "Khiêm tốn nhún nhường, lấy thấp làm cao, hanh thông bền vững"),
    ("Khôn", "Chấn"): (16, "Lôi Địa Dự", "Vui vẻ, hưng phấn, chuẩn bị trước sẽ thuận, tránh chủ quan"),
    ("Chấn", "Đoài"): (17, "Trạch Lôi Tùy", "Thuận thời mà theo, linh hoạt thích nghi với hoàn cảnh"),
    ("Tốn", "Cấn"): (18, "Sơn Phong Cổ", "Chỉnh đốn cái cũ mục nát, cải cách tận gốc để mở vận mới"),
    ("Đoài", "Khôn"): (19, "Địa Trạch Lâm", "Đang đà phát triển lớn mạnh, cần lo xa trước khi thịnh cực"),
    ("Khôn", "Tốn"): (20, "Phong Địa Quán", "Quan sát thấu đáo, nhìn rộng trông xa trước khi hành động"),
    ("Chấn", "Ly"): (21, "Hỏa Lôi Phệ Hạp", "Cắn đứt trở ngại, xử lý dứt khoát và công minh"),
    ("Ly", "Cấn"): (22, "Sơn Hỏa Bí", "Trang sức, văn vẻ, đẹp đẽ bề ngoài; việc nhỏ thuận, việc lớn cần thực chất"),
    ("Khôn", "Cấn"): (23, "Sơn Địa Bác", "Bào mòn suy giảm, không nên mạo hiểm, giữ gốc chờ phục hồi"),
    ("Chấn", "Khôn"): (24, "Địa Lôi Phục", "Dương khí trở lại, bước ngoặt hồi sinh, khởi đầu chu kỳ mới"),
    ("Chấn", "Càn"): (25, "Thiên Lôi Vô Vọng", "Chân thực không vọng cầu, thuận tự nhiên và giữ chính đạo"),
    ("Càn", "Cấn"): (26, "Sơn Thiên Đại Súc", "Tích lũy lớn về tài đức, sẵn sàng cho việc trọng đại"),
    ("Chấn", "Cấn"): (27, "Sơn Lôi Di", "Nuôi dưỡng thân tâm, cẩn trọng lời ăn tiếng nói và nguồn nuôi dưỡng"),
    ("Tốn", "Đoài"): (28, "Trạch Phong Đại Quá", "Áp lực vượt ngưỡng, cần hành động phi thường nhưng giữ trụ vững"),
    ("Khảm", "Khảm"): (29, "Thuần Khảm", "Hiểm trở trùng trùng, giữ tâm thành tín và kiên định như nước chảy"),
    ("Ly", "Ly"): (30, "Thuần Ly", "Sáng suốt, bám vào điều chính đáng để tỏa sáng bền lâu"),
    ("Cấn", "Đoài"): (31, "Trạch Sơn Hàm", "Cảm ứng tự nhiên, đồng điệu tình cảm, hợp tác chân thành"),
    ("Tốn", "Chấn"): (32, "Lôi Phong Hằng", "Bền bỉ, kiên trì lâu dài, giữ vững nguyên tắc mà vẫn linh hoạt"),
    ("Cấn", "Càn"): (33, "Thiên Sơn Độn", "Rút lui chiến lược đúng lúc để bảo toàn lực lượng"),
    ("Càn", "Chấn"): (34, "Lôi Thiên Đại Tráng", "Khí thế mạnh mẽ, cần giữ lễ nghĩa chính đáng, tránh hung hăng"),
    ("Khôn", "Ly"): (35, "Hỏa Địa Tấn", "Thăng tiến rõ rệt, được trọng dụng, mặt trời mọc trên mặt đất"),
    ("Ly", "Khôn"): (36, "Địa Hỏa Minh Di", "Ánh sáng bị che khuất, nên giấu tài giữ mình chờ qua giai đoạn tối"),
    ("Ly", "Tốn"): (37, "Phong Hỏa Gia Nhân", "Gia đạo, nội bộ ổn định, mỗi người giữ đúng vai trò của mình"),
    ("Đoài", "Ly"): (38, "Hỏa Trạch Khuê", "Trái chiều, bất đồng góc nhìn; việc nhỏ vẫn làm được nếu biết tôn trọng khác biệt"),
    ("Cấn", "Khảm"): (39, "Thủy Sơn Kiển", "Gặp trở ngại phía trước, nên dừng lại soi xét mình và tìm quý nhân"),
    ("Khảm", "Chấn"): (40, "Lôi Thủy Giải", "Tháo gỡ bế tắc, giải tỏa áp lực, nên hành động nhanh gọn khi nút thắt mở"),
    ("Đoài", "Cấn"): (41, "Sơn Trạch Tổn", "Giảm bớt cái thừa để nuôi cái gốc, hy sinh nhỏ trước lợi lớn sau"),
    ("Chấn", "Tốn"): (42, "Phong Lôi Ích", "Tăng ích, thuận lợi mở rộng, làm việc thiện và cải tiến"),
    ("Càn", "Đoài"): (43, "Trạch Thiên Quải", "Quyết đoán loại bỏ phần xấu, hành động công khai nhưng chớ quá cực đoan"),
    ("Tốn", "Càn"): (44, "Thiên Phong Cấu", "Gặp gỡ bất ngờ, cơ duyên thoáng qua, cần tỉnh táo trước cám dỗ"),
    ("Khôn", "Đoài"): (45, "Trạch Địa Tụy", "Tụ hội nhân tài, tập hợp nguồn lực, cần có người cầm trịch vững"),
    ("Tốn", "Khôn"): (46, "Địa Phong Thăng", "Vươn lên từng bước vững chắc như cây mọc từ đất, gặp quý nhân trợ giúp"),
    ("Khảm", "Đoài"): (47, "Trạch Thủy Khốn", "Khốn quẫn thiếu nguồn lực, lời nói khó thuyết phục, cần kiên tâm giữ chí"),
    ("Tốn", "Khảm"): (48, "Thủy Phong Tỉnh", "Giếng nước nuôi người, khai thác giá trị cốt lõi bền vững"),
    ("Ly", "Đoài"): (49, "Trạch Hỏa Cách", "Cải cách, đổi mới triệt để khi thời cơ đã chín muồi"),
    ("Tốn", "Ly"): (50, "Hỏa Phong Đỉnh", "Vững vàng như chiếc đỉnh, đổi mới thể chế, nuôi dưỡng tài năng và thành tựu"),
    ("Chấn", "Chấn"): (51, "Thuần Chấn", "Chấn động bất ngờ, giữ bình tĩnh vượt qua cơn sốc sẽ hóa cát"),
    ("Cấn", "Cấn"): (52, "Thuần Cấn", "Dừng lại đúng lúc, tĩnh tâm, biết điểm dừng là trí tuệ"),
    ("Cấn", "Tốn"): (53, "Phong Sơn Tiệm", "Tiến triển tuần tự từng bước, không đốt cháy giai đoạn, bền lâu"),
    ("Đoài", "Chấn"): (54, "Lôi Trạch Quy Muội", "Vị thế phụ thuộc hoặc vội vã, cần cẩn trọng trong cam kết và hợp tác"),
    ("Ly", "Chấn"): (55, "Lôi Hỏa Phong", "Thịnh vượng rực rỡ như mặt trời giữa trưa, tận dụng thời cơ nhưng phòng lúc xế"),
    ("Cấn", "Ly"): (56, "Hỏa Sơn Lữ", "Lữ khách xa nhà, hoàn cảnh biến động, nên mềm mỏng khiêm nhường"),
    ("Tốn", "Tốn"): (57, "Thuần Tốn", "Thuận theo gió, thấm nhuần nhẹ nhàng nhưng bền bỉ, cần rõ mục tiêu"),
    ("Đoài", "Đoài"): (58, "Thuần Đoài", "Vui vẻ, giao tiếp cởi mở, hòa hợp chân thành sẽ mang lại lợi ích"),
    ("Khảm", "Tốn"): (59, "Phong Thủy Hoán", "Tan rã băng giá, hóa giải bế tắc, cần quy tụ lòng người lại"),
    ("Đoài", "Khảm"): (60, "Thủy Trạch Tiết", "Tiết chế, kỷ luật chừng mực; tiết độ vừa phải thì hanh thông, quá khắc khổ sẽ gãy"),
    ("Đoài", "Tốn"): (61, "Phong Trạch Trung Phu", "Chân thành từ nội tâm, chữ tín cảm hóa được cả việc khó"),
    ("Cấn", "Chấn"): (62, "Lôi Sơn Tiểu Quá", "Chỉ nên làm việc nhỏ, hạ thấp kỳ vọng, cẩn trọng tỉ mỉ"),
    ("Ly", "Khảm"): (63, "Thủy Hỏa Ký Tế", "Việc đã thành công, cần phòng ngừa lơi lỏng kẻo cuối chặng sinh loạn"),
    ("Khảm", "Ly"): (64, "Hỏa Thủy Vị Tế", "Chưa hoàn tất, còn đang chuyển giao, kiên nhẫn cẩn trọng bước cuối sẽ thành"),
}


def build_eight_palaces():
    """Generate exact Jing Fang 8-Palace table (64 hexagrams -> palace, element, The, Ung, type)."""
    table = {}
    steps = [
        ("Bát Thuần", [], 6, 3),
        ("Nhất Thế", [0], 1, 4),
        ("Nhị Thế", [1], 2, 5),
        ("Tam Thế", [2], 3, 6),
        ("Tứ Thế", [3], 4, 1),
        ("Ngũ Thế", [4], 5, 2),
        ("Du Hồn", [3], 4, 1),
        ("Quy Hồn", [0, 1, 2], 3, 6),
    ]
    for tri_bits, info in TRIGRAMS.items():
        cur = list(tri_bits) + list(tri_bits)
        pure_bits = tuple(cur)
        for label, flip_indices, the_pos, ung_pos in steps:
            for idx in flip_indices:
                cur[idx] ^= 1
            table[tuple(cur)] = {
                "palace": info["name"],
                "palace_element": info["element"],
                "pure_bits": pure_bits,
                "category": label,
                "the": the_pos,
                "ung": ung_pos,
            }
    return table


EIGHT_PALACES = build_eight_palaces()


def six_relation(palace_el, branch_el):
    diff = (ELEMENT_ORDER.index(branch_el) - ELEMENT_ORDER.index(palace_el)) % 5
    return {0: "Huynh Đệ", 1: "Tử Tôn", 2: "Thê Tài", 3: "Quan Quỷ", 4: "Phụ Mẫu"}[diff]


def maihoa_relation(the_el, dung_el):
    diff = (ELEMENT_ORDER.index(dung_el) - ELEMENT_ORDER.index(the_el)) % 5
    return {
        0: "Tỷ hòa (đồng hành — thuận lợi, ngang sức)",
        4: "Dụng sinh Thể (Đại Cát — dễ thành, có quý nhân/lợi lộc tự đến)",
        1: "Thể sinh Dụng (Hao tổn — tốn công sức/tiền bạc cho việc này)",
        2: "Thể khắc Dụng (Tiểu Cát — chủ động kiểm soát được, cố gắng sẽ thành)",
        3: "Dụng khắc Thể (Hung / Áp lực — trở ngại lớn, cần thận trọng phòng thủ)",
    }[diff]


def describe_hexagram(bits6):
    low = TRIGRAMS[tuple(bits6[0:3])]
    up = TRIGRAMS[tuple(bits6[3:6])]
    num, name, summary = HEXAGRAMS[(low["name"], up["name"])]
    branches = NAJIA_LOWER[low["name"]] + NAJIA_UPPER[up["name"]]
    palace_info = EIGHT_PALACES[tuple(bits6)]
    return {
        "number": num,
        "name": name,
        "summary": summary,
        "upper": up,
        "lower": low,
        "bits": bits6,
        "branches": branches,
        "palace": palace_info["palace"],
        "palace_element": palace_info["palace_element"],
        "category": palace_info["category"],
        "the": palace_info["the"],
        "ung": palace_info["ung"],
        "pure_bits": palace_info["pure_bits"],
    }


def cast_coins():
    rng = secrets.SystemRandom()
    return [sum(3 if rng.randint(0, 1) == 1 else 2 for _ in range(3)) for _ in range(6)]


def cast_maihoa(nums=None, now=None):
    if nums:
        a, b = nums
        total = a + b
    else:
        now = now or datetime.datetime.now()
        a = now.year + now.month + now.day
        b = a + now.hour
        total = b
    up_idx = (a % 8) or 8
    low_idx = (b % 8) or 8
    moving_line = (total % 6) or 6
    bits6 = list(NUM_TO_TRIGRAM_BITS[low_idx]) + list(NUM_TO_TRIGRAM_BITS[up_idx])
    return [(9 if bit == 1 else 6) if i == moving_line else (7 if bit == 1 else 8) for i, bit in enumerate(bits6, start=1)]


def main():
    parser = argparse.ArgumentParser(description="Gieo quẻ Kinh Dịch & Lục Hào Full Option")
    parser.add_argument("--method", choices=["coins", "maihoa"], default="coins", help="Phương pháp gieo quẻ")
    parser.add_argument("--lines", default="", help="Nhập tay 6 hào từ hào 1 đến hào 6, vd: 7,8,9,7,6,8")
    parser.add_argument("--nums", type=int, nargs=2, default=None, help="2 con số cho Mai Hoa Dịch Số")
    parser.add_argument("--date", default=None, help="Ngày gieo YYYY-MM-DD (mặc định hôm nay)")
    parser.add_argument("--question", default="", help="Câu hỏi")
    parser.add_argument("--json", action="store_true", help="Xuất JSON")
    args = parser.parse_args()

    now = datetime.datetime.now()
    if args.date:
        yy, mm, dd = [int(x) for x in args.date.split("-")]
        now = datetime.datetime(yy, mm, dd, now.hour, now.minute)

    solar = Solar.fromYmdHms(now.year, now.month, now.day, now.hour, now.minute, 0)
    ec = solar.getLunar().getEightChar()
    month_gz = f"{CN_TO_VI_STEM[ec.getMonthGan()]} {CN_TO_VI_BRANCH[ec.getMonthZhi()]}"
    day_stem = CN_TO_VI_STEM[ec.getDayGan()]
    day_branch = CN_TO_VI_BRANCH[ec.getDayZhi()]
    day_gz = f"{day_stem} {day_branch}"
    tuan_khong = [CN_TO_VI_BRANCH[ch] for ch in ec.getDayXunKong()]

    if args.lines:
        lines = [int(x.strip()) for x in args.lines.split(",") if x.strip()]
        if len(lines) != 6 or any(v not in (6, 7, 8, 9) for v in lines):
            raise SystemExit("Lỗi: --lines phải gồm đúng 6 số trong {6, 7, 8, 9}.")
        method_name = "Nhập tay 6 hào"
    elif args.method == "maihoa":
        lines = cast_maihoa(args.nums, now)
        method_name = f"Mai Hoa Dịch Số ({'số ' + str(args.nums) if args.nums else 'theo thời gian'})"
    else:
        lines = cast_coins()
        method_name = "Gieo 3 đồng xu (Lục Hào / Chu Dịch)"

    primary_bits = [1 if v in (7, 9) else 0 for v in lines]
    relating_bits = [0 if v == 9 else (1 if v == 6 else (1 if v == 7 else 0)) for v in lines]
    nuclear_bits = [primary_bits[1], primary_bits[2], primary_bits[3],
                    primary_bits[2], primary_bits[3], primary_bits[4]]

    moving = [i + 1 for i, v in enumerate(lines) if v in (6, 9)]
    primary = describe_hexagram(primary_bits)
    nuclear = describe_hexagram(nuclear_bits)
    relating = describe_hexagram(relating_bits) if moving else None

    # Six Beasts & Six Relations for each of the 6 lines
    b_start = BEAST_START[day_stem]
    palace_el = primary["palace_element"]
    present_rels = set()
    line_details = []
    for i in range(6):
        br = primary["branches"][i]
        el = BRANCH_ELEMENT[br]
        rel = six_relation(palace_el, el)
        present_rels.add(rel)
        beast = SIX_BEASTS[(b_start + i) % 6]
        is_mov = (lines[i] in (6, 9))
        changed_info = None
        if is_mov and relating:
            c_br = relating["branches"][i]
            c_el = BRANCH_ELEMENT[c_br]
            c_rel = six_relation(palace_el, c_el)
            changed_info = f"-> {c_rel} {c_br} ({c_el})"
        role = "Thế" if (i + 1) == primary["the"] else ("Ứng" if (i + 1) == primary["ung"] else "")
        line_details.append({
            "line": i + 1,
            "value": lines[i],
            "symbol": "———" if primary_bits[i] == 1 else "— —",
            "moving": is_mov,
            "beast": beast,
            "relation": rel,
            "branch": br,
            "element": el,
            "tuan_khong": br in tuan_khong,
            "role": role,
            "changed": changed_info,
        })

    # Phuc Than (Hidden Spirits) if any of the 5 relations is missing
    all_5_rels = ["Phụ Mẫu", "Huynh Đệ", "Tử Tôn", "Thê Tài", "Quan Quỷ"]
    missing_rels = [r for r in all_5_rels if r not in present_rels]
    phuc_than = []
    if missing_rels:
        pure_hex = describe_hexagram(list(primary["pure_bits"]))
        for i in range(6):
            p_br = pure_hex["branches"][i]
            p_el = BRANCH_ELEMENT[p_br]
            p_rel = six_relation(palace_el, p_el)
            if p_rel in missing_rels:
                phuc_than.append(f"{p_rel} {p_br} ({p_el}) phục dưới Hào {i + 1} ({line_details[i]['relation']} {line_details[i]['branch']})")

    # Mai Hoa The/Dung
    the_dung = None
    if moving:
        low_mov = any(m <= 3 for m in moving)
        up_mov = any(m >= 4 for m in moving)
        if low_mov and not up_mov:
            the_q, dung_q, the_pos = primary["upper"], primary["lower"], "Thượng Quái"
        elif up_mov and not low_mov:
            the_q, dung_q, the_pos = primary["lower"], primary["upper"], "Hạ Quái"
        else:
            the_q, dung_q, the_pos = primary["lower"], primary["upper"], "Hạ Quái (mặc định)"
        the_dung = {
            "the_pos": the_pos,
            "the": f"{the_q['name']} ({the_q['element']})",
            "dung": f"{dung_q['name']} ({dung_q['element']})",
            "relation": maihoa_relation(the_q["element"], dung_q["element"]),
        }

    result = {
        "method": method_name,
        "date": now.strftime("%Y-%m-%d"),
        "nguyet_kien": month_gz,
        "nhat_than": day_gz,
        "tuan_khong": tuan_khong,
        "question": args.question,
        "moving_lines": moving,
        "primary": {k: v for k, v in primary.items() if k != "pure_bits"},
        "nuclear": {k: v for k, v in nuclear.items() if k != "pure_bits"},
        "relating": ({k: v for k, v in relating.items() if k != "pure_bits"} if relating else None),
        "lines": line_details,
        "phuc_than": phuc_than,
        "the_dung": the_dung,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"=== KINH DỊCH & LỤC HÀO FULL OPTION — {method_name} ===")
    print(f"Ngày gieo  : {result['date']} | Nguyệt Kiến: {month_gz} | Nhật Thần: {day_gz} | Tuần Không: {'–'.join(tuan_khong)}")
    if args.question:
        print(f"Câu hỏi    : {args.question}")
    print(f"Quẻ Chủ    : #{primary['number']} {primary['name']} (Cung {primary['palace']} — Hành {primary['palace_element']} — {primary['category']})")
    print(f"Quẻ Hỗ     : #{nuclear['number']} {nuclear['name']} ({nuclear['summary']})")
    if relating:
        print(f"Quẻ Biến   : #{relating['number']} {relating['name']} (Hào động: {moving})")
    else:
        print("Quẻ Biến   : Không có hào động (Quẻ Tĩnh)")
    print("-" * 88)
    print(f"{'HÀO':<6} {'LỤC THÚ':<12} {'LỤC THÂN & NẠP GIÁP':<24} {'TƯỢNG':<8} {'THẾ/ỨNG':<8} {'BIẾN HÓA'}")
    print("-" * 88)
    for ld in reversed(line_details):
        tk = " [KHÔNG]" if ld["tuan_khong"] else ""
        mov_mark = "o" if ld["value"] == 9 else ("x" if ld["value"] == 6 else " ")
        ng = f"{ld['relation']} {ld['branch']} ({ld['element']}){tk}"
        print(f"Hào {ld['line']:<2} {ld['beast']:<12} {ng:<24} {ld['symbol']} {mov_mark:<3} {ld['role']:<8} {ld['changed'] or ''}")
    print("-" * 88)
    if phuc_than:
        print("Phục Thần  : " + "; ".join(phuc_than))
    print(f"Đại ý Chủ  : {primary['summary']}")
    if relating:
        print(f"Đại ý Biến : {relating['summary']}")
    if the_dung:
        print(f"Mai Hoa Thể–Dụng: Thể={the_dung['the']} ({the_dung['the_pos']}) | Dụng={the_dung['dung']} => {the_dung['relation']}")


if __name__ == "__main__":
    main()
