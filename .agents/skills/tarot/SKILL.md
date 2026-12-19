---
name: tarot
description: >-
  Thực hiện trải bài và luận giải Tarot chuẩn hệ Rider-Waite-Smith (78 lá, có xuôi/ngược).
  Sử dụng skill này khi người dùng muốn bói Tarot, rút bài Tarot, xem tình yêu, công việc,
  tài chính, đưa ra quyết định, hoặc hỏi ý nghĩa các lá bài Tarot.
---

# Tarot Reading Skill (Rider-Waite-Smith)

Skill này giúp thực hiện trải bài Tarot khách quan bằng script rút bài ngẫu nhiên thật sự, sau đó luận giải sâu sắc, mạch lạc và có chiều sâu tâm lý.

## Quy trình thực hiện

1. **Làm rõ câu hỏi & chọn trải bài**
   - Nếu câu hỏi còn mơ hồ, chọn trải bài **3 lá** (Quá khứ – Hiện tại – Tương lai hoặc Tình huống – Trở ngại – Lời khuyên).
   - Các trải bài có sẵn trong script:
     - `1`: 1 lá (Thông điệp ngày mới / Câu trả lời nhanh)
     - `3`: 3 lá (Tình huống – Thử thách – Lời khuyên)
     - `love`: 5 lá (Tình yêu / Mối quan hệ)
     - `career`: 5 lá (Công việc / Sự nghiệp / Tài chính)
     - `decision`: 5 lá (So sánh 2 lựa chọn A vs B)
     - `celtic`: 10 lá (Celtic Cross — toàn cảnh chuyên sâu)
   - Nếu người dùng đã tự rút bài sẵn (bài thật), bỏ qua bước chạy script và luận trực tiếp theo các lá họ cung cấp.

2. **Chạy script rút bài ngẫu nhiên**
   - Luôn chạy script [draw_tarot.py](./scripts/draw_tarot.py) thay vì tự nghĩ ra tên lá bài:
     ```powershell
     python .agents/skills/tarot/scripts/draw_tarot.py --spread 3 --question "Câu hỏi của người dùng"
     ```
   - Tuỳ chọn thêm:
     - `--count N`: rút số lá tuỳ chỉnh (ví dụ `--spread custom --count 4`)
     - `--no-reversed`: chỉ rút bài xuôi (nếu người dùng yêu cầu)

3. **Đọc tài liệu tham chiếu khi cần**
   - Tham khảo [spreads_and_elements.md](./references/spreads_and_elements.md) để phân tích tương tác Nguyên tố (Lửa – Nước – Khí – Đất), tỷ lệ Ẩn Chính/Ẩn Phụ, lá Hoàng Gia (Court Cards) và cách đọc bài ngược.

4. **Cấu trúc bài luận giải**
   - **Tổng quan trải bài**: Liệt kê rõ các lá đã rút (tên tiếng Anh + Việt, Xuôi/Ngược, vị trí).
   - **Bức tranh năng lượng chung**: Tỷ lệ Ẩn Chính (nghiệp lực/bước ngoặt lớn) vs Ẩn Phụ (đời thường), sự trội/thiếu của 4 nguyên tố (Gậy/Lửa, Cốc/Nước, Kiếm/Khí, Tiền/Đất).
   - **Luận chi tiết từng vị trí**: Gắn ý nghĩa lá bài trực tiếp vào bối cảnh câu hỏi, kết nối mạch truyện giữa các lá với nhau thay vì dịch rời rạc từng từ khoá.
   - **Tổng kết & Lời khuyên hành động**: Đưa ra 2–3 gợi ý thực tế, tích cực, trao quyền chủ động cho người hỏi.

## Nguyên tắc luận giải
- **Không định mệnh cực đoan**: Tarot phản ánh năng lượng hiện tại và xu hướng nếu giữ nguyên quỹ đạo, không phải bản án bất biến.
- **Không phán đoán y khoa / pháp lý / sinh tử**: Luôn khuyên người dùng tìm chuyên gia khi liên quan đến sức khỏe, pháp luật hoặc tài chính rủi ro cao.
- **Giọng văn**: Ấm áp, tinh tế, khách quan, tránh hù doạ (đặc biệt với các lá như *Death*, *The Tower*, *The Devil*, *Ten of Swords* — luôn giải thích chiều chuyển hoá của chúng).
