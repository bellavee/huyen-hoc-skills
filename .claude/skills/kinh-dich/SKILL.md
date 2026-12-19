---
name: kinh-dich
description: >-
  Gieo quẻ và luận giải Kinh Dịch full option: Chu Dịch 64 quẻ, Mai Hoa Dịch Số (Thể/Dụng),
  và Lục Hào Bốc Phệ chuyên sâu (Nguyệt Kiến, Nhật Thần, Tuần Không, Bát Cung, Thế/Ứng,
  Nạp Giáp, Lục Thân, Lục Thú, Phục Thần). Sử dụng skill này khi người dùng muốn gieo quẻ
  Kinh Dịch, xem Lục Hào, hỏi cát hung sự việc, lập quẻ Mai Hoa, hoặc tra 64 quẻ.
---

# Kinh Dịch & Lục Hào Skill — Full Option

Skill này kết hợp trọn vẹn 3 tầng của Dịch học trong cùng một script:
1. **Chu Dịch (64 quẻ + Quẻ Hỗ + Quẻ Biến + Hào Động)**.
2. **Mai Hoa Dịch Số (Thể – Dụng Ngũ Hành)**.
3. **Lục Hào Bốc Phệ (Nguyệt Kiến, Nhật Thần, Tuần Không, Bát Cung Kinh Phòng, Thế/Ứng, Nạp Giáp, Lục Thân, Lục Thú, Phục Thần)**.

## Quy trình thực hiện

1. **Chạy script gieo quẻ**
   - **Gieo 3 đồng xu (mặc định)**:
     ```powershell
     python .claude/skills/kinh-dich/scripts/cast_iching.py --method coins --question "Câu hỏi của người dùng"
     ```
   - **Người dùng tự gieo 6 hào** (từ hào 1 đến hào 6):
     ```powershell
     python .claude/skills/kinh-dich/scripts/cast_iching.py --lines 7,8,9,7,6,8 --question "Câu hỏi"
     ```
   - **Mai Hoa Dịch Số** (theo 2 số hoặc theo thời gian hiện tại):
     ```powershell
     python .claude/skills/kinh-dich/scripts/cast_iching.py --method maihoa --nums 5 8 --question "Câu hỏi"
     ```

2. **Đọc tài liệu quy tắc luận giải**
   - Tham khảo [interpretation_rules.md](./references/interpretation_rules.md) để áp dụng đúng quy tắc Chu Hy, Thể–Dụng và chọn **Dụng Thần Lục Thân** theo chủ đề câu hỏi:
     - Hỏi tiền bạc / kinh doanh / bạn gái-vợ (nam hỏi): lấy **Thê Tài** làm Dụng Thần.
     - Hỏi công danh / việc làm / kiện tụng / bạn trai-chồng (nữ hỏi): lấy **Quan Quỷ** làm Dụng Thần.
     - Hỏi thi cử / giấy tờ / hợp đồng / nhà cửa / cha mẹ: lấy **Phụ Mẫu** làm Dụng Thần.
     - Hỏi con cái / giải lo / đầu tư nguồn sinh tài / sức khỏe hồi phục: lấy **Tử Tôn** làm Dụng Thần.
     - Hỏi bạn bè / đối tác cạnh tranh: lấy **Huynh Đệ** làm Dụng Thần.

3. **Cấu trúc bài luận giải**
   - **Bảng Quẻ Lục Hào đầy đủ**: Nhật Nguyệt, Tuần Không, 6 hào (Lục Thú, Lục Thân, Nạp Giáp, Thế/Ứng, Hào động & Biến hóa), Phục Thần (nếu có).
   - **Phân tích Lục Hào (Trọng tâm thực chiến)**:
     - Xác định **Dụng Thần** theo câu hỏi, xem vượng/suy theo Nguyệt Kiến & Nhật Thần, có bị Tuần Không hay nhật/nguyệt xung khắc không.
     - Xét hào **Thế** (bản thân) và hào **Ứng** (đối phương/sự việc), Hào Động (hóa tiến/hóa thoái/hồi đầu sinh/hồi đầu khắc) và Lục Thú bổ trợ sắc thái.
   - **Kết hợp Chu Dịch & Mai Hoa**: Tượng Quẻ Chủ – Quẻ Hỗ – Quẻ Biến và quan hệ Thể–Dụng để tăng độ sắc nét.
   - **Chốt Cát/Hung & Lời khuyên ứng xử**: Rõ ràng, thực tế, nêu thời điểm ứng kỳ (nếu rõ) và hướng hành động tối ưu.
