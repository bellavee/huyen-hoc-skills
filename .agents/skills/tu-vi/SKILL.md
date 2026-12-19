---
name: tu-vi
description: >-
  Lập và luận giải lá số Tử Vi Đẩu Số full 100+ sao dùng engine SylarLong/iztro (py-iztro):
  đủ 14 Chính Tinh kèm độ sáng Miếu/Vượng/Đắc/Hãm, Lục Cát, Lục Sát, Phụ/Tạp Tinh,
  Tuần/Triệt, 4 Vòng Sao (Trường Sinh, Bác Sĩ, Thái Tuế, Tướng Tinh), Tứ Hóa, Đại Hạn và Lưu Niên.
  Sử dụng skill này khi người dùng muốn xem Tử Vi, lập lá số Tử Vi, luận Mệnh-Thân, 12 cung,
  Tứ Hóa, đại vận, lưu niên, tình duyên, công danh, tài bạch.
---

# Tử Vi Đẩu Số Skill — Full 100+ Sao

Skill này sử dụng engine mã nguồn mở **`SylarLong/iztro`** (`py-iztro`, ngôn ngữ `vi-VN`) kết hợp tính **Tuần / Triệt / Bản Mệnh Nạp Âm** chuẩn Việt Nam, cho ra trọn bộ 12 cung với hơn 100 sao, độ sáng Miếu/Vượng/Đắc/Bình/Hãm và vận hạn Đại Hạn – Lưu Niên cho năm bất kỳ.

## Quy trình thực hiện

1. **Thu thập thông tin đầu vào**
   - Cần: **Ngày – Tháng – Năm sinh** (Dương lịch hoặc Âm lịch), **Giờ sinh** (24h), **Giới tính**.
   - Nếu người dùng muốn xem hạn của năm cụ thể, truyền thêm `--target-date YYYY-MM-DD`.

2. **Chạy script lập lá số Tử Vi**
   - Từ **Dương lịch**:
     ```powershell
     python .agents/skills/tu-vi/scripts/calc_tuvi.py --solar-date 1995-08-15 --time 09:30 --gender nu
     ```
   - Từ **Âm lịch**:
     ```powershell
     python .agents/skills/tu-vi/scripts/calc_tuvi.py --lunar-date 1995-07-20 --time 09:30 --gender nu
     ```
     (Thêm `--leap-month` nếu sinh tháng nhuận.)
   - **Phái an sao** (`--school`, mặc định `vn`):
     - `vn`: an **Hỏa Tinh / Linh Tinh** theo phái Việt Nam (Dương Nam, Âm Nữ: Hỏa thuận, Linh nghịch; Âm Nam, Dương Nữ: ngược lại) và dùng **bảng độ sáng VN** cho 14 Chính Tinh cùng Kình Dương, Đà La, Địa Không, Địa Kiếp. Nguồn VN gộp Miếu với Vượng nên nhiều sao hiện nhãn `Miếu/Vượng`. Hỏa/Linh không gắn độ sáng vì các nguồn VN còn mâu thuẫn. Sao chưa có bảng VN (như Văn Xương, Văn Khúc) giữ độ sáng iztro, có ghi `bảng TQ`.
     - `cn`: giữ nguyên cách an của iztro (sách Trung Quốc: Hỏa/Linh luôn đi thuận, bảng độ sáng Trung Quốc).
   - Lưu ý: với tuổi Tỵ Dậu Sửu, có phái VN cho Hỏa khởi ở Tuất, Linh khởi ở Mão (thay vì Hỏa Mão, Linh Tuất). Script theo cách phổ biến (Hỏa Mão, Linh Tuất); nếu người dùng theo phái kia thì nêu rõ khi luận.

3. **Đọc tài liệu tham chiếu**
   - Tham khảo [tuvi_stars_and_palaces.md](./references/tuvi_stars_and_palaces.md) để tổng hợp Cách Cục, Chính Tinh, Tứ Hóa và Thân cư 6 cung.

4. **Cấu trúc bài luận giải Tử Vi Full Option**
   - **Tổng quan Mệnh – Cục – Mệnh/Thân Chủ**: Bản Mệnh Nạp Âm, Cục, thế đứng của **Tuần / Triệt** trên lá số.
   - **Luận Cung Mệnh & Cung Thân (Tam Phương Tứ Chính)**:
     - Đánh giá độ sáng Chính Tinh (Miếu/Vượng/Đắc/Hãm), sự hội chiếu của **Lục Cát** (Tả Hữu, Xương Khúc, Khôi Việt), **Lục Sát** (Kình Đà, Không Kiếp, Hỏa Linh), **Lộc Tồn – Thiên Mã** và **Tuần/Triệt**.
     - Nếu Mệnh **Vô Chính Diệu**, mượn Chính Tinh cung Thiên Di xung chiếu và xét vai trò của Tuần/Triệt (đặc biệt đắc cách nếu có Tuần/Triệt án ngữ).
   - **Luận chuyên sâu các cung trọng tâm**: Quan Lộc, Tài Bạch, Điền Trạch, Phu Thê, Phúc Đức, Thiên Di tùy theo câu hỏi của người xem.
   - **Tứ Hóa gốc & Lưu Tứ Hóa**: Nêu rõ điểm phát tài/danh (Hóa Lộc, Quyền, Khoa) và điểm nút cần rèn luyện (Hóa Kỵ).
   - **Đại Hạn & Lưu Niên hiện tại**: Phân tích cung Đại Hạn, cung Lưu Niên, Lưu Tứ Hóa và đưa ra lời khuyên hành động thực tế.
