#!/usr/bin/env python3
"""
Tu Vi Dau So (Zi Wei Dou Shu) Full-Option Chart Calculator powered by SylarLong/iztro (py-iztro).
Includes:
- 100+ stars (14 Major Stars with Mieu/Vuong/Dac/Binh/Ham brightness + Tu Hoa, Minor Stars, Adjective Stars)
- 4 Rings: Truong Sinh, Bac Si, Thai Tue, Tuong Tinh
- Vietnamese Tuan (Tuan Trung Khong Vong) & Triet (Triet Lo Khong Vong)
- Menh Chu, Than Chu, Ban Menh Nap Am, Cuc
- Dai Han, Tieu Han, and Horoscope (Dai Van + Luu Nien + Tu Hoa Luu Nien) for any target date
"""
import argparse
import datetime
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from py_iztro import Astro
from py_iztro.core.models import ConfigModel

STEMS = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
BRANCHES = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]

NAP_AM_30 = [
    "Hải Trung Kim", "Lư Trung Hỏa", "Đại Lâm Mộc", "Lộ Bàng Thổ", "Kiếm Phong Kim",
    "Sơn Đầu Hỏa", "Giản Hạ Thủy", "Thành Đầu Thổ", "Bạch Lạp Kim", "Dương Liễu Mộc",
    "Tuyền Trung Thủy", "Ốc Thượng Thổ", "Tích Lịch Hỏa", "Tùng Bách Mộc", "Trường Lưu Thủy",
    "Sa Trung Kim", "Sơn Hạ Hỏa", "Bình Địa Mộc", "Bích Thượng Thổ", "Kim Bạch Kim",
    "Phú Đăng Hỏa", "Thiên Hà Thủy", "Đại Trạch Thổ", "Thoa Xuyến Kim", "Tang Đố Mộc",
    "Đại Khê Thủy", "Sa Trung Thổ", "Thiên Thượng Hỏa", "Thạch Lựu Mộc", "Đại Hải Thủy",
]

TRIET_BY_STEM = {
    "Giáp": ("Thân", "Dậu"), "Kỷ": ("Thân", "Dậu"),
    "Ất": ("Ngọ", "Mùi"), "Canh": ("Ngọ", "Mùi"),
    "Bính": ("Thìn", "Tỵ"), "Tân": ("Thìn", "Tỵ"),
    "Đinh": ("Dần", "Mão"), "Nhâm": ("Dần", "Mão"),
    "Mậu": ("Tý", "Sửu"), "Quý": ("Tý", "Sửu"),
}


# ---------------------------------------------------------------------------
# Phái Việt Nam (--school vn, mặc định)
# iztro an sao theo sách Trung Quốc. Hai chỗ khác phái Việt Nam được sửa ở đây:
#   1. Hỏa Tinh / Linh Tinh: VN đổi chiều theo âm dương nam nữ.
#   2. Độ sáng sao: dùng bảng VN thay cho bảng của iztro.
# ---------------------------------------------------------------------------
MV = "Miếu/Vượng"  # nguồn VN gộp Miếu và Vượng; chỉ tách khi có nguồn tách rõ


def _bright(*levels):
    table = {}
    for label, branches in levels:
        for b in branches.split():
            table[b] = label
    return table


# Bảng độ sáng 14 chính tinh. Nguồn: amlichvietnam.vn (bảng miếu–hãm 14 chính tinh) và
# hocvienlyso.org (14 chính tinh) — hai bảng trùng nhau từng cung. Miếu/Vượng chỉ tách cho
# Tử Vi, Tham Lang, Thất Sát (có nguồn tách rõ); còn lại để gộp "Miếu/Vượng".
VN_BRIGHTNESS = {
    "Tử Vi": _bright(("Miếu", "Dần Thân Tỵ Ngọ"), ("Vượng", "Thìn Tuất"), ("Đắc", "Sửu Mùi Hợi Tý"), ("Bình", "Mão Dậu")),
    "Thiên Cơ": _bright((MV, "Thìn Tuất Mão Dậu Tỵ Thân Mùi"), ("Đắc", "Ngọ Tý Sửu"), ("Hãm", "Dần Hợi")),
    "Thái Dương": _bright((MV, "Dần Mão Thìn Tỵ Ngọ"), ("Đắc", "Sửu Mùi"), ("Hãm", "Thân Dậu Tuất Hợi Tý")),
    "Vũ Khúc": _bright((MV, "Thìn Tuất Sửu Mùi Dần Thân Tý Ngọ"), ("Đắc", "Mão Dậu"), ("Hãm", "Tỵ Hợi")),
    "Thiên Đồng": _bright((MV, "Tý Dần Thân"), ("Đắc", "Mão Tỵ Hợi"), ("Hãm", "Ngọ Dậu Thìn Tuất Sửu Mùi")),
    "Liêm Trinh": _bright((MV, "Dần Thân Tý Ngọ Thìn Tuất"), ("Đắc", "Sửu Mùi"), ("Hãm", "Tỵ Hợi Mão Dậu")),
    "Thiên Phủ": _bright((MV, "Dần Thân Tý Ngọ Thìn Tuất"), ("Đắc", "Tỵ Hợi Mùi"), ("Bình", "Sửu Mão Dậu")),
    "Thái Âm": _bright((MV, "Thân Dậu Tuất Hợi Tý"), ("Đắc", "Sửu Mùi"), ("Hãm", "Dần Mão Thìn Tỵ Ngọ")),
    "Tham Lang": _bright(("Miếu", "Sửu Mùi"), ("Vượng", "Thìn Tuất"), ("Đắc", "Dần Thân"), ("Hãm", "Tỵ Hợi Tý Ngọ Mão Dậu")),
    "Cự Môn": _bright((MV, "Tý Ngọ Mão Dậu Dần"), ("Đắc", "Thân Hợi"), ("Hãm", "Tỵ Thìn Tuất Sửu Mùi")),
    "Thiên Tướng": _bright((MV, "Dần Thân Tý Ngọ Thìn Tuất"), ("Đắc", "Sửu Mùi Tỵ Hợi"), ("Hãm", "Mão Dậu")),
    "Thiên Lương": _bright((MV, "Dần Thân Tý Ngọ Thìn Tuất Mão"), ("Đắc", "Sửu Mùi"), ("Hãm", "Tỵ Hợi Dậu")),
    "Thất Sát": _bright(("Miếu", "Dần Thân Tý Ngọ"), ("Vượng", "Tỵ Hợi"), ("Đắc", "Sửu Mùi"), ("Hãm", "Mão Dậu Thìn Tuất")),
    "Phá Quân": _bright((MV, "Tý Ngọ Sửu Mùi"), ("Đắc", "Thìn Tuất"), ("Hãm", "Dần Thân Tỵ Hợi Mão Dậu")),
}

# Sát tinh: nguồn VN chỉ ghi cung Đắc địa, các cung còn lại coi là Hãm.
VN_SAT_DAC = {
    "Kình Dương": "Thìn Tuất Sửu Mùi".split(),
    "Đà La": "Dần Thân Tỵ Hợi".split(),
    "Địa Không": "Dần Thân Tỵ Hợi".split(),
    "Địa Kiếp": "Dần Thân Tỵ Hợi".split(),
}

# Hỏa/Linh: độ sáng còn nhiều nguồn VN mâu thuẫn, nên không gắn nhãn.
HOA_LINH = ("Hỏa Tinh", "Linh Tinh")
# Cung khởi (tính là giờ Tý) theo tam hợp năm sinh: (Hỏa Tinh, Linh Tinh)
HOA_LINH_START = {
    "Dần": ("Sửu", "Mão"), "Ngọ": ("Sửu", "Mão"), "Tuất": ("Sửu", "Mão"),
    "Thân": ("Dần", "Tuất"), "Tý": ("Dần", "Tuất"), "Thìn": ("Dần", "Tuất"),
    "Tỵ": ("Mão", "Tuất"), "Dậu": ("Mão", "Tuất"), "Sửu": ("Mão", "Tuất"),
    "Hợi": ("Dậu", "Tuất"), "Mão": ("Dậu", "Tuất"), "Mùi": ("Dậu", "Tuất"),
}
YANG_STEMS = {"Giáp", "Bính", "Mậu", "Canh", "Nhâm"}


def vn_hoa_linh(year_stem, year_branch, is_male, hour_branch_idx):
    """An Hỏa/Linh phái VN: Dương Nam, Âm Nữ -> Hỏa thuận, Linh nghịch; Âm Nam, Dương Nữ -> ngược lại."""
    hoa_start, linh_start = HOA_LINH_START[year_branch]
    forward_hoa = (year_stem in YANG_STEMS) == is_male
    step_hoa = 1 if forward_hoa else -1
    hoa = BRANCHES[(BRANCHES.index(hoa_start) + step_hoa * hour_branch_idx) % 12]
    linh = BRANCHES[(BRANCHES.index(linh_start) - step_hoa * hour_branch_idx) % 12]
    return hoa, linh


def star_brightness(s, branch, school):
    if school == "vn":
        if s.name in VN_BRIGHTNESS:
            return VN_BRIGHTNESS[s.name].get(branch, "")
        if s.name in VN_SAT_DAC:
            return "Đắc" if branch in VN_SAT_DAC[s.name] else "Hãm"
        if s.name in HOA_LINH:
            return ""
    b = s.brightness or ""
    if b == "Hạn":  # iztro vi-VN dịch 陷 thành "Hạn"
        b = "Hãm"
    if b and school == "vn":
        b += ", bảng TQ"  # sao chưa có bảng VN: giữ độ sáng iztro, ghi rõ nguồn
    return b


def hour_to_iztro_time_index(hour):
    """Map 24h hour (0..23) to iztro time_index: 0=Early Ty(00), 1=Suu(1-2), ..., 11=Hoi(21-22), 12=Late Ty(23)."""
    if hour == 23:
        return 12
    if hour == 0:
        return 0
    return (hour + 1) // 2


def compute_tuan_triet_napam(year_stem_vi, year_branch_vi):
    s_idx = STEMS.index(year_stem_vi)
    b_idx = BRANCHES.index(year_branch_vi)
    # Find sexagenary index
    idx60 = next(i for i in range(60) if i % 10 == s_idx and i % 12 == b_idx)
    nap_am = NAP_AM_30[idx60 // 2]
    # Tuan Khong: the 2 branches not paired in this 10-day cycle
    xun_start_branch = (b_idx - s_idx) % 12
    tuan = (BRANCHES[(xun_start_branch - 2) % 12], BRANCHES[(xun_start_branch - 1) % 12])
    triet = TRIET_BY_STEM[year_stem_vi]
    return nap_am, tuan, triet


def fmt_star(s, branch, school):
    parts = [s.name]
    b = star_brightness(s, branch, school)
    if b:
        parts.append(f"({b})")
    if s.mutagen:
        parts.append(f"[Hóa {s.mutagen}]")
    return " ".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Lập lá số Tử Vi Đẩu Số Full 100+ sao (SylarLong/iztro)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--solar-date", help="Ngày sinh Dương lịch YYYY-MM-DD")
    group.add_argument("--lunar-date", help="Ngày sinh Âm lịch YYYY-MM-DD")
    parser.add_argument("--leap-month", action="store_true", help="Đánh dấu tháng nhuận khi dùng --lunar-date")
    parser.add_argument("--time", required=True, help="Giờ sinh HH:MM (24h)")
    parser.add_argument("--gender", required=True, choices=["nam", "nu", "male", "female"], help="Giới tính")
    parser.add_argument("--target-date", default=datetime.date.today().strftime("%Y-%m-%d"), help="Ngày xem vận hạn YYYY-MM-DD")
    parser.add_argument("--year-divide", choices=["normal", "exact"], default="normal", help="Phân năm Tử Vi: normal=Mùng 1 Tết (chuẩn VN, mặc định), exact=Lập Xuân")
    parser.add_argument("--school", choices=["vn", "cn"], default="vn", help="Phái an sao: vn=Việt Nam (mặc định: Hỏa/Linh đổi chiều theo âm dương nam nữ, bảng độ sáng VN), cn=giữ nguyên iztro (sách Trung Quốc)")
    parser.add_argument("--json", action="store_true", help="Xuất JSON")
    args = parser.parse_args()

    hour = int(args.time.split(":")[0])
    time_idx = hour_to_iztro_time_index(hour)
    gender_cn = "男" if args.gender.lower() in ("nam", "male", "m") else "女"

    astro = Astro()
    astro.config(ConfigModel(year_divide=args.year_divide, horoscope_divide=args.year_divide))
    if args.solar_date:
        r = astro.by_solar(args.solar_date, time_idx, gender_cn, True, "vi-VN")
    else:
        r = astro.by_lunar(args.lunar_date, time_idx, gender_cn, args.leap_month, True, "vi-VN")

    # Determine Tu Vi year stem/branch:
    # - exact (Lap Xuan): from r.chinese_date
    # - normal (Mung 1 Tet, VN standard): from r.lunar_date's year (converted from Chinese digits)
    cn_digits = {"〇": "0", "零": "0", "一": "1", "二": "2", "三": "3", "四": "4", "五": "5", "六": "6", "七": "7", "八": "8", "九": "9"}
    if args.year_divide == "normal" and "年" in r.lunar_date:
        ly_str = "".join(cn_digits.get(ch, ch) for ch in r.lunar_date.split("年")[0])
        ly_int = int(ly_str)
        year_stem_vi = STEMS[(ly_int - 4) % 10]
        year_branch_vi = BRANCHES[(ly_int - 4) % 12]
    else:
        gz_tokens = r.chinese_date.replace("-", " ").split()
        year_stem_vi, year_branch_vi = gz_tokens[0], gz_tokens[1]
    nap_am, tuan, triet = compute_tuan_triet_napam(year_stem_vi, year_branch_vi)

    is_male = gender_cn == "男"
    hoa_branch = linh_branch = None
    if args.school == "vn":
        hour_branch_idx = 0 if time_idx == 12 else time_idx  # Tý muộn vẫn là giờ Tý
        hoa_branch, linh_branch = vn_hoa_linh(year_stem_vi, year_branch_vi, is_male, hour_branch_idx)

    horo = r.horoscope(args.target_date)
    decadal_palace = r.palaces[horo.decadal.index]
    yearly_palace = r.palaces[horo.yearly.index]

    palaces_out = []
    than_palace_name = ""
    for p in r.palaces:
        if p.is_body_palace:
            than_palace_name = p.name
        extra_marks = []
        if p.earthly_branch in tuan:
            extra_marks.append("TUẦN")
        if p.earthly_branch in triet:
            extra_marks.append("TRIỆT")

        br = p.earthly_branch
        minor = [fmt_star(s, br, args.school) for s in p.minor_stars
                 if not (args.school == "vn" and s.name in HOA_LINH)]
        if br == hoa_branch:
            minor.append("Hỏa Tinh")
        if br == linh_branch:
            minor.append("Linh Tinh")

        palaces_out.append({
            "index": p.index,
            "name": p.name,
            "is_than": p.is_body_palace,
            "can_chi": f"{p.heavenly_stem} {p.earthly_branch}",
            "branch": p.earthly_branch,
            "tuan_triet": extra_marks,
            "dai_han": f"{p.decadal.range[0]}–{p.decadal.range[1]} tuổi",
            "major_stars": [fmt_star(s, br, args.school) for s in p.major_stars] or ["(Vô Chính Diệu)"],
            "minor_stars": minor,
            "adjective_stars": [s.name for s in p.adjective_stars],
            "rings": {
                "Trường Sinh": p.changsheng12,
                "Bác Sĩ": p.boshi12,
                "Thái Tuế": p.suiqian12,
                "Tướng Tinh": p.jiangqian12,
            },
        })

    output = {
        "engine": "SylarLong/iztro (py-iztro)",
        "school": "Việt Nam" if args.school == "vn" else "Trung Quốc (iztro gốc)",
        "solar_date": r.solar_date,
        "lunar_date": r.lunar_date,
        "bazi": r.chinese_date,
        "time": f"{r.time} ({r.time_range})",
        "gender": "Nam" if gender_cn == "男" else "Nữ",
        "ban_menh": nap_am,
        "cuc": r.five_elements_class,
        "menh_chu": r.soul,
        "than_chu": r.body,
        "menh_branch": r.earthly_branch_of_soul_palace,
        "than_branch": r.earthly_branch_of_body_palace,
        "than_cu": than_palace_name,
        "tuan": list(tuan),
        "triet": list(triet),
        "horoscope": {
            "target_date": args.target_date,
            "dai_han_palace": f"{decadal_palace.name} ({decadal_palace.heavenly_stem} {decadal_palace.earthly_branch}, {decadal_palace.decadal.range[0]}–{decadal_palace.decadal.range[1]} tuổi)",
            "luu_nien_ganzhi": f"{horo.yearly.heavenly_stem} {horo.yearly.earthly_branch}",
            "luu_nien_palace": f"{yearly_palace.name} ({yearly_palace.heavenly_stem} {yearly_palace.earthly_branch})",
            "luu_nien_tu_hoa": dict(zip(["Lưu Hóa Lộc", "Lưu Hóa Quyền", "Lưu Hóa Khoa", "Lưu Hóa Kỵ"], horo.yearly.mutagen)),
        },
        "palaces": palaces_out,
    }

    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
        return

    print(f"=== LÁ SỐ TỬ VI ĐẨU SỐ FULL 100+ SAO (Engine: SylarLong/iztro | Phân năm: {'Mùng 1 Tết - Chuẩn VN' if args.year_divide == 'normal' else 'Lập Xuân'} | Phái an sao: {output['school']}) ===")
    print(f"Dương lịch : {r.solar_date} | Âm lịch: {r.lunar_date} | Năm Tử Vi: {year_stem_vi} {year_branch_vi} | Giờ: {r.time} ({r.time_range})")
    print(f"Tứ Trụ     : {r.chinese_date} | Giới tính: {output['gender']}")
    print(f"Bản Mệnh   : {nap_am} | Cục: {r.five_elements_class}")
    print(f"Mệnh Chủ   : {r.soul} | Thân Chủ: {r.body}")
    print(f"An Mệnh    : Cung {r.earthly_branch_of_soul_palace} | An Thân: Cung {r.earthly_branch_of_body_palace} (Thân cư {than_palace_name})")
    print(f"Tuần Không : {tuan[0]}–{tuan[1]} | Triệt Lộ: {triet[0]}–{triet[1]}")
    print("=" * 88)
    for p in palaces_out:
        tag_than = " [THÂN]" if p["is_than"] else ""
        tag_tt = f" [{', '.join(p['tuan_triet'])}]" if p["tuan_triet"] else ""
        print(f"▶ {p['name'].upper()}{tag_than} ({p['can_chi']}){tag_tt} — Đại Hạn: {p['dai_han']}")
        print(f"   Chính Tinh : {', '.join(p['major_stars'])}")
        print(f"   Phụ/Sát    : {', '.join(p['minor_stars']) if p['minor_stars'] else '(Không)'}")
        print(f"   Tạp Tinh   : {', '.join(p['adjective_stars']) if p['adjective_stars'] else '(Không)'}")
        rg = p["rings"]
        print(f"   4 Vòng Sao : Trường Sinh={rg['Trường Sinh']} | Bác Sĩ={rg['Bác Sĩ']} | Thái Tuế={rg['Thái Tuế']} | Tướng Tinh={rg['Tướng Tinh']}")
    print("=" * 88)
    h = output["horoscope"]
    print(f"VẬN HẠN TẠI NGÀY {h['target_date']}:")
    print(f"  • Đại Hạn hiện tại : Cung {h['dai_han_palace']}")
    print(f"  • Lưu Niên ({h['luu_nien_ganzhi']}): Cung {h['luu_nien_palace']}")
    print(f"  • Lưu Tứ Hóa       : " + ", ".join(f"{k}={v}" for k, v in h["luu_nien_tu_hoa"].items()))


if __name__ == "__main__":
    main()
