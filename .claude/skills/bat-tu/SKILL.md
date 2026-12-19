---
name: bat-tu
description: >-
  Lập và luận giải lá số Bát Tự (Tứ Trụ / Tử Bình / BaZi) full option dùng engine
  6tail/lunar-python chuẩn Tiết Khí thiên văn. Sử dụng skill này khi người dùng muốn
  xem Bát Tự, Tứ Trụ, Nhật Chủ, Dụng Thần, Hỷ Thần, Thập Thần, 12 Trường Sinh, Thần Sát,
  Đại Vận (đúng tuổi khởi vận), Lưu Niên, tính cách, sự nghiệp, tài vận hoặc hợp tuổi.
---

# Bát Tự (Tứ Trụ / BaZi) Skill — Full Option

Skill này sử dụng thư viện mã nguồn mở **`6tail/lunar-python`** để lập lá số Tứ Trụ chuẩn Tiết Khí thiên văn tới từng giây, tính đủ **Thập Thần, Tàng Can, 12 Trường Sinh, Thai Nguyên, Mệnh/Thân Cung, Tuần Không, Thần Sát, tuổi khởi Đại Vận chính xác và Lưu Niên**.

## Quy trình thực hiện

1. **Thu thập thông tin đầu vào**
   - Cần: **Ngày – Tháng – Năm sinh Dương lịch**, **Giờ sinh** (bỏ trống được nếu không nhớ, vẫn xem 3 trụ), và **Giới tính**.
   - Có thể thêm `--target-year YYYY` nếu người dùng muốn xem Lưu Niên của năm khác năm hiện tại.

2. **Chạy script lập Tứ Trụ**
   - Luôn chạy [calc_bazi.py](./scripts/calc_bazi.py):
     ```powershell
     python .claude/skills/bat-tu/scripts/calc_bazi.py --date 1995-08-15 --time 09:30 --gender nu
     ```
   - Tuỳ chọn `--sect 1` nếu người dùng theo phái giờ Tý muộn (23h–24h) tính sang Can ngày hôm sau (mặc định `--sect 2` giữ Can ngày cũ).

3. **Đọc tài liệu tham chiếu**
   - Tham khảo [bazi_framework.md](./references/bazi_framework.md) để đánh giá chuẩn Vượng/Nhược Nhật Chủ, tìm Dụng Thần/Hỷ Thần (Phù ức, Điều hậu) và quan hệ Hình – Xung – Hợp – Hại.

4. **Cấu trúc bài luận giải Bát Tự**
   - **Bảng Tứ Trụ & Thông số cốt lõi**: 4 trụ, Nạp Âm, Thai Nguyên, Mệnh Cung, Tuần Không, 12 Trường Sinh, Thần Sát nổi bật.
   - **Nhật Chủ & Tính cách**: Đặc trưng Can ngày + Thập Thần trội + Thần Sát (Đào Hoa, Dịch Mã, Thiên Ất, Văn Xương...).
   - **Cân bằng Ngũ Hành & Dụng Thần / Hỷ Thần**: Phân tích Vượng/Nhược và chỉ rõ hành cần bổ trợ (màu sắc, môi trường, ngành nghề, phương hướng).
   - **Sự nghiệp, Tài vận & Tình cảm**: Luận theo Quan/Sát, Ấn, Thực/Thương, Tài tinh và Cung Phu Thê (Chi ngày).
   - **Đại Vận (đúng tuổi khởi vận) & Lưu Niên hiện tại**: Phân tích đại vận đang đi qua và năm hiện tại tương tác ra sao với Dụng Thần và các trụ gốc.
   - **Lời khuyên thực tế**: Đưa ra hướng hành động cụ thể, tránh định mệnh cực đoan.
