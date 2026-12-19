#!/usr/bin/env python3
"""
BaZi (Tu Tru / Four Pillars of Destiny) Calculator — Full Option powered by 6tail/lunar-python.
Computes:
- Exact 4 Pillars (Solar Terms accurate to the second via lunar-python)
- Ten Gods (Thap Than), Hidden Stems (Tang Can), NaYin (Nap Am)
- 12 Life Stages (Thap Nhi Truong Sinh) for all 4 pillars
- Exact Dai Van start age (years/months/days), 9 Dai Van cycles, and current Liu Nian (Luu Nien)
- Thai Nguyen, Menh Cung, Than Cung, Tuan Khong (Xun Kong)
- Major Shen Sha (Than Sat: Thien At Quy Nhan, Van Xuong, Loc Than, Duong Nhan, Dao Hoa, Dich Ma, Hoa Cai)
"""
import argparse
import datetime
import json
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
CN_TO_VI_DISHI = {
    "长生": "Trường Sinh", "沐浴": "Mộc Dục", "冠带": "Quan Đới", "临官": "Lâm Quan",
    "帝旺": "Đế Vượng", "衰": "Suy", "病": "Bệnh", "死": "Tử",
    "墓": "Mộ", "绝": "Tuyệt", "胎": "Thai", "养": "Dưỡng",
}
CN_TO_VI_SHISHEN = {
    "比肩": "Tỷ Kiên", "劫财": "Kiếp Tài", "食神": "Thực Thần", "伤官": "Thương Quan",
    "偏财": "Thiên Tài", "正财": "Chính Tài", "七杀": "Thất Sát", "正官": "Chính Quan",
    "偏印": "Thiên Ấn", "正印": "Chính Ấn", "日主": "Nhật Chủ",
}
CN_TO_VI_NAYIN = {
    "海中金": "Hải Trung Kim", "炉中火": "Lư Trung Hỏa", "大林木": "Đại Lâm Mộc",
    "路旁土": "Lộ Bàng Thổ", "剑锋金": "Kiếm Phong Kim", "山头火": "Sơn Đầu Hỏa",
    "涧下水": "Giản Hạ Thủy", "城头土": "Thành Đầu Thổ", "白蜡金": "Bạch Lạp Kim",
    "杨柳木": "Dương Liễu Mộc", "泉中水": "Tuyền Trung Thủy", "屋上土": "Ốc Thượng Thổ",
    "霹雳火": "Tích Lịch Hỏa", "松柏木": "Tùng Bách Mộc", "长流水": "Trường Lưu Thủy",
    "砂中金": "Sa Trung Kim", "山下火": "Sơn Hạ Hỏa", "平地木": "Bình Địa Mộc",
    "壁上土": "Bích Thượng Thổ", "金箔金": "Kim Bạch Kim", "覆灯火": "Phú Đăng Hỏa",
    "天河水": "Thiên Hà Thủy", "大驿土": "Đại Trạch Thổ", "钗钏金": "Thoa Xuyến Kim",
    "桑柘木": "Tang Đố Mộc", "大溪水": "Đại Khê Thủy", "沙中土": "Sa Trung Thổ",
    "天上火": "Thiên Thượng Hỏa", "石榴木": "Thạch Lựu Mộc", "大海水": "Đại Hải Thủy",
}

STEM_ELEMENT = {
    "Giáp": "Mộc", "Ất": "Mộc", "Bính": "Hỏa", "Đinh": "Hỏa", "Mậu": "Thổ",
    "Kỷ": "Thổ", "Canh": "Kim", "Tân": "Kim", "Nhâm": "Thủy", "Quý": "Thủy",
}
STEM_YINYANG = {
    "Giáp": "Dương", "Ất": "Âm", "Bính": "Dương", "Đinh": "Âm", "Mậu": "Dương",
    "Kỷ": "Âm", "Canh": "Dương", "Tân": "Âm", "Nhâm": "Dương", "Quý": "Âm",
}
BRANCH_ELEMENT = {
    "Tý": "Thủy", "Sửu": "Thổ", "Dần": "Mộc", "Mão": "Mộc", "Thìn": "Thổ", "Tỵ": "Hỏa",
    "Ngọ": "Hỏa", "Mùi": "Thổ", "Thân": "Kim", "Dậu": "Kim", "Tuất": "Thổ", "Hợi": "Thủy",
}
ELEMENT_ORDER = ["Mộc", "Hỏa", "Thổ", "Kim", "Thủy"]

# Shen Sha (Than Sat) lookup tables
THIEN_AT = {
    "Giáp": ["Sửu", "Mùi"], "Mậu": ["Sửu", "Mùi"], "Canh": ["Sửu", "Mùi"],
    "Ất": ["Tý", "Thân"], "Kỷ": ["Tý", "Thân"],
    "Bính": ["Hợi", "Dậu"], "Đinh": ["Hợi", "Dậu"],
    "Nhâm": ["Mão", "Tỵ"], "Quý": ["Mão", "Tỵ"],
    "Tân": ["Dần", "Ngọ"],
}
VAN_XUONG = {
    "Giáp": "Tỵ", "Ất": "Ngọ", "Bính": "Thân", "Đinh": "Dậu", "Mậu": "Thân",
    "Kỷ": "Dậu", "Canh": "Hợi", "Tân": "Tý", "Nhâm": "Dần", "Quý": "Mão",
}
LOC_THAN = {
    "Giáp": "Dần", "Ất": "Mão", "Bính": "Tỵ", "Đinh": "Ngọ", "Mậu": "Tỵ",
    "Kỷ": "Ngọ", "Canh": "Thân", "Tân": "Dậu", "Nhâm": "Hợi", "Quý": "Tý",
}
DUONG_NHAN = {
    "Giáp": "Mão", "Ất": "Dần", "Bính": "Ngọ", "Đinh": "Tỵ", "Mậu": "Ngọ",
    "Kỷ": "Tỵ", "Canh": "Dậu", "Tân": "Thân", "Nhâm": "Tý", "Quý": "Hợi",
}
TAM_HOP_GROUP = {
    "Thân": "Thủy", "Tý": "Thủy", "Thìn": "Thủy",
    "Dần": "Hỏa", "Ngọ": "Hỏa", "Tuất": "Hỏa",
    "Tỵ": "Kim", "Dậu": "Kim", "Sửu": "Kim",
    "Hợi": "Mộc", "Mão": "Mộc", "Mùi": "Mộc",
}
DAO_HOA_BY_GROUP = {"Thủy": "Dậu", "Hỏa": "Mão", "Kim": "Ngọ", "Mộc": "Tý"}
DICH_MA_BY_GROUP = {"Thủy": "Dần", "Hỏa": "Thân", "Kim": "Hợi", "Mộc": "Tỵ"}
HOA_CAI_BY_GROUP = {"Thủy": "Thìn", "Hỏa": "Tuất", "Kim": "Sửu", "Mộc": "Mùi"}


def tr_gz(gz_cn):
    if not gz_cn or len(gz_cn) < 2:
        return ""
    return f"{CN_TO_VI_STEM.get(gz_cn[0], gz_cn[0])} {CN_TO_VI_BRANCH.get(gz_cn[1], gz_cn[1])}"


def tr_xk(xk_cn):
    return "".join(CN_TO_VI_BRANCH.get(ch, ch) + " " for ch in xk_cn).strip()


def calc_than_sat(day_stem, year_branch, day_branch, all_branches):
    result = []
    checks = [
        ("Thiên Ất Quý Nhân", THIEN_AT.get(day_stem, [])),
        ("Văn Xương Quý Nhân", [VAN_XUONG.get(day_stem, "")]),
        ("Lộc Thần", [LOC_THAN.get(day_stem, "")]),
        ("Dương Nhẫn", [DUONG_NHAN.get(day_stem, "")]),
    ]
    for name, targets in checks:
        hits = [b for b in all_branches if b in targets]
        if hits:
            result.append(f"{name} (tại {', '.join(dict.fromkeys(hits))})")

    for ref_label, ref_b in [("Chi Năm", year_branch), ("Chi Ngày", day_branch)]:
        grp = TAM_HOP_GROUP.get(ref_b)
        if not grp:
            continue
        for name, tbl in [
            ("Đào Hoa", DAO_HOA_BY_GROUP),
            ("Dịch Mã", DICH_MA_BY_GROUP),
            ("Hoa Cái", HOA_CAI_BY_GROUP),
        ]:
            t = tbl[grp]
            if t in all_branches:
                entry = f"{name} (tại {t}, theo {ref_label})"
                if entry not in result:
                    result.append(entry)
    return result


def main():
    parser = argparse.ArgumentParser(description="Tính lá số Bát Tự Full Option (6tail/lunar-python)")
    parser.add_argument("--date", required=True, help="Ngày sinh Dương lịch YYYY-MM-DD")
    parser.add_argument("--time", default=None, help="Giờ sinh HH:MM (24h), bỏ trống nếu không rõ")
    parser.add_argument("--gender", default="nam", choices=["nam", "nu", "male", "female"], help="Giới tính")
    parser.add_argument("--sect", type=int, default=2, choices=[1, 2], help="Phái giờ Tý muộn (23h-24h): 2=giữ ngày cũ (mặc định), 1=sang ngày mới")
    parser.add_argument("--target-year", type=int, default=datetime.date.today().year, help="Năm xem Lưu Niên (mặc định năm hiện tại)")
    parser.add_argument("--json", action="store_true", help="Xuất JSON")
    args = parser.parse_args()

    y, m, d = [int(x) for x in args.date.split("-")]
    has_time = args.time is not None
    if has_time:
        parts = args.time.split(":")
        hh = int(parts[0])
        mm = int(parts[1]) if len(parts) > 1 else 0
    else:
        hh, mm = 12, 0

    solar = Solar.fromYmdHms(y, m, d, hh, mm, 0)
    lunar = solar.getLunar()
    ec = lunar.getEightChar()
    ec.setSect(args.sect)

    is_male = args.gender.lower() in ("nam", "male", "m")
    yun = ec.getYun(1 if is_male else 0)

    raw_pillars = [
        ("Trụ Năm (Niên)", ec.getYearGan(), ec.getYearZhi(), ec.getYearShiShenGan(), ec.getYearHideGan(), ec.getYearShiShenZhi(), ec.getYearNaYin(), ec.getYearDiShi()),
        ("Trụ Tháng (Nguyệt)", ec.getMonthGan(), ec.getMonthZhi(), ec.getMonthShiShenGan(), ec.getMonthHideGan(), ec.getMonthShiShenZhi(), ec.getMonthNaYin(), ec.getMonthDiShi()),
        ("Trụ Ngày (Nhật)", ec.getDayGan(), ec.getDayZhi(), "日主", ec.getDayHideGan(), ec.getDayShiShenZhi(), ec.getDayNaYin(), ec.getDayDiShi()),
    ]
    if has_time:
        raw_pillars.append(
            ("Trụ Giờ (Thời)", ec.getTimeGan(), ec.getTimeZhi(), ec.getTimeShiShenGan(), ec.getTimeHideGan(), ec.getTimeShiShenZhi(), ec.getTimeNaYin(), ec.getTimeDiShi())
        )

    el_counts = {e: 0 for e in ELEMENT_ORDER}
    pillars = []
    all_branches = []
    for label, gan_cn, zhi_cn, ss_cn, hide_gans, hide_ss, nayin_cn, dishi_cn in raw_pillars:
        s_vi = CN_TO_VI_STEM[gan_cn]
        b_vi = CN_TO_VI_BRANCH[zhi_cn]
        all_branches.append(b_vi)
        el_counts[STEM_ELEMENT[s_vi]] += 1
        el_counts[BRANCH_ELEMENT[b_vi]] += 1
        hidden = [f"{CN_TO_VI_STEM[g]} ({CN_TO_VI_SHISHEN.get(ss, ss)})" for g, ss in zip(hide_gans, hide_ss)]
        pillars.append({
            "pillar": label,
            "stem": s_vi,
            "branch": b_vi,
            "ganzhi": f"{s_vi} {b_vi}",
            "stem_element": STEM_ELEMENT[s_vi],
            "branch_element": BRANCH_ELEMENT[b_vi],
            "ten_god": CN_TO_VI_SHISHEN.get(ss_cn, ss_cn),
            "hidden_stems": hidden,
            "nap_am": CN_TO_VI_NAYIN.get(nayin_cn, nayin_cn),
            "truong_sinh": CN_TO_VI_DISHI.get(dishi_cn, dishi_cn),
        })

    dm = pillars[2]["stem"]
    dm_el = STEM_ELEMENT[dm]
    m_el = BRANCH_ELEMENT[pillars[1]["branch"]]
    diff_m = (ELEMENT_ORDER.index(dm_el) - ELEMENT_ORDER.index(m_el)) % 5
    season_map = {
        0: "Đắc Lệnh (Vượng — cùng hành Nguyệt Lệnh)",
        1: "Đắc Lệnh (Tướng — được Nguyệt Lệnh sinh)",
        4: "Thất Lệnh (Hưu — sinh xuất cho Nguyệt Lệnh)",
        3: "Thất Lệnh (Tù — khắc Nguyệt Lệnh nhưng hao lực)",
        2: "Thất Lệnh (Tử — bị Nguyệt Lệnh khắc)",
    }

    # Dai Van list + current Dai Van & Liu Nian
    da_yun_list = []
    current_dv = None
    current_ln = None
    for dy in yun.getDaYun():
        gz = tr_gz(dy.getGanZhi())
        if not gz:
            continue
        item = {
            "ganzhi": gz,
            "start_age": dy.getStartAge(),
            "end_age": dy.getEndAge(),
            "start_year": dy.getStartYear(),
            "end_year": dy.getEndYear(),
        }
        da_yun_list.append(item)
        if dy.getStartYear() <= args.target_year <= dy.getEndYear():
            current_dv = item
            for ln in dy.getLiuNian():
                if ln.getYear() == args.target_year:
                    current_ln = {"year": ln.getYear(), "age": ln.getAge(), "ganzhi": tr_gz(ln.getGanZhi())}

    than_sat = calc_than_sat(dm, pillars[0]["branch"], pillars[2]["branch"], all_branches)

    result = {
        "engine": "6tail/lunar-python",
        "solar_date": args.date,
        "time": args.time if has_time else None,
        "gender": "Nam" if is_male else "Nữ",
        "day_master": f"{dm} ({STEM_YINYANG[dm]} {dm_el})",
        "season_status": season_map[diff_m],
        "nap_am_year": pillars[0]["nap_am"],
        "thai_nguyen": tr_gz(ec.getTaiYuan()),
        "menh_cung": tr_gz(ec.getMingGong()),
        "than_cung": tr_gz(ec.getShenGong()),
        "tuan_khong": {"Trụ Năm": tr_xk(ec.getYearXunKong()), "Trụ Ngày": tr_xk(ec.getDayXunKong())},
        "element_counts": el_counts,
        "pillars": pillars,
        "than_sat": than_sat,
        "dai_van_start": f"{yun.getStartYear()} năm {yun.getStartMonth()} tháng {yun.getStartDay()} ngày sau sinh ({yun.getStartSolar().toYmd()})",
        "dai_van_direction": "Thuận hành" if yun.isForward() else "Nghịch hành",
        "dai_van": da_yun_list[:9],
        "target_year": args.target_year,
        "current_dai_van": current_dv,
        "current_luu_nien": current_ln,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print("=== LÁ SỐ BÁT TỰ FULL OPTION (Engine: 6tail/lunar-python) ===")
    print(f"Dương lịch : {args.date} {'lúc ' + args.time if has_time else '(không rõ giờ)'} | Giới tính: {result['gender']}")
    print(f"Nhật Chủ   : {result['day_master']} — {result['season_status']}")
    print(f"Nạp Âm Năm : {result['nap_am_year']} | Thai Nguyên: {result['thai_nguyen']} | Mệnh Cung: {result['menh_cung']} | Thân Cung: {result['than_cung']}")
    print(f"Tuần Không : Năm ({result['tuan_khong']['Trụ Năm']}) | Ngày ({result['tuan_khong']['Trụ Ngày']})")
    print("-" * 82)
    for p in pillars:
        print(f"{p['pillar']:<20}: {p['ganzhi']:<11} | {p['ten_god']:<11} | {p['stem_element']}/{p['branch_element']:<4} | 12 Vận: {p['truong_sinh']}")
        print(f"   Tàng Can: {', '.join(p['hidden_stems'])} | Nạp Âm: {p['nap_am']}")
    print("-" * 82)
    ec_d = result["element_counts"]
    print(f"Ngũ Hành bề mặt: Mộc={ec_d['Mộc']}, Hỏa={ec_d['Hỏa']}, Thổ={ec_d['Thổ']}, Kim={ec_d['Kim']}, Thủy={ec_d['Thủy']}")
    print(f"Thần Sát   : {'; '.join(than_sat) if than_sat else 'Không có sao nổi bật'}")
    print(f"Khởi Vận   : {result['dai_van_start']} ({result['dai_van_direction']})")
    print("Chuỗi Đại Vận:")
    for dv in result["dai_van"]:
        mark = "  <-- ĐANG ĐI QUA" if current_dv and dv["ganzhi"] == current_dv["ganzhi"] else ""
        print(f"  {dv['start_age']:>2}–{dv['end_age']:<2} tuổi ({dv['start_year']}–{dv['end_year']}): {dv['ganzhi']}{mark}")
    if current_ln:
        print(f"Lưu Niên {current_ln['year']} ({current_ln['age']} tuổi): {current_ln['ganzhi']}")


if __name__ == "__main__":
    main()
