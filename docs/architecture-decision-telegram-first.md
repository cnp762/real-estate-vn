# ADR - Telegram First Interface

## Status

Accepted

## Context

Project đang triển khai theo hướng personal use, cần tốc độ thực thi và chi phí bảo trì thấp. Việc xây web frontend riêng ở giai đoạn đầu tạo thêm khối lượng mà chưa tăng giá trị tương ứng.

## Decision

- Dùng Telegram làm control UI chính.
- Dùng backend Python làm lõi xử lý dữ liệu và spatial query.
- Tách lớp prompt/process để gọi AI local service (Qwen/Gemma) khi có rule cần AI.
- Trả kết quả qua Telegram và xuất KML cho Google My Maps/Earth.
- Mini App là phương án mở rộng, không phải điều kiện bắt buộc của MVP.

## Consequences

Ưu điểm:

- Ship nhanh hơn so với build frontend riêng.
- Giảm chi phí phát triển/duy trì cho một người vận hành.
- Luồng người dùng rõ: gửi vị trí -> nhận kết quả -> mở lớp KML khi cần.

Trade-off:

- UX map tương tác sâu chưa tối ưu trong giai đoạn đầu.
- Phụ thuộc vào giới hạn trải nghiệm của Telegram chat UI.

## Review trigger

Xem xét mở Mini App hoặc frontend riêng khi có một trong các điều kiện:

- Nhu cầu điều hướng map/overlay phức tạp tăng rõ.
- Số lượng truy vấn và người dùng tăng.
- Cần dashboard phân tích trực quan theo thời gian thực.
