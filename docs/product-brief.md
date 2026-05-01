# Product Brief - Real Estate Lookup

## 1) Problem statement

Thông tin quy hoạch hiện đang nằm rời rạc trong nhiều định dạng kỹ thuật (DWG, PDF scan, ảnh raster), khó tra cứu nhanh theo vị trí thực tế. Người dùng cá nhân hoặc nhà đầu tư nhỏ mất nhiều thời gian đối chiếu thủ công, dễ sai sót khi ra quyết định.

## 2) Product goal

Tạo một công cụ tra cứu quy hoạch theo tọa độ Google Maps, điều khiển qua Telegram, giúp người dùng:

- Gửi tọa độ hoặc link location Google Maps qua Telegram.
- Nhận thông tin loại quy hoạch và lớp liên quan.
- Nhận link/lớp hiển thị KML để mở bằng Google My Maps hoặc Google Earth khi cần xem trực quan.

## 3) Target users

- Nhà đầu tư cá nhân cần kiểm tra nhanh trước khi khảo sát.
- Môi giới nhỏ lẻ cần đối chiếu thông tin quy hoạch khi tư vấn.
- Người mua ở thực cần kiểm tra rủi ro quy hoạch cơ bản.

## 4) Jobs to be done

- "Khi tôi xem một vị trí trên Google Maps, tôi muốn biết khu đất đó nằm trong loại quy hoạch nào để giảm rủi ro quyết định sai."
- "Khi nhận một bản đồ quy hoạch PDF hoặc DWG, tôi muốn hệ thống tự xử lý để tra cứu được ngay thay vì số hóa thủ công."

## 5) MVP scope (Phase 1)

In-scope:

- Ingest dữ liệu quy hoạch từ DWG/PDF/Raster.
- Georeference tự động cho PDF/ảnh.
- Phân loại lớp đất dựa trên màu/pattern ở mức đủ dùng.
- API tra cứu theo tọa độ (point-in-polygon).
- Telegram bot command/control: gửi tọa độ, gửi Google Maps link, nhận kết quả tra cứu.
- Cơ chế xuất KML cơ bản để mở trên Google My Maps/Earth.

Out-of-scope cho MVP:

- Quy trình QA phức tạp nhiều người duyệt.
- Hệ thống monitor và alert nâng cao.
- Tối ưu đa tenant hoặc kiến trúc phân tán.
- Xây web frontend riêng ở giai đoạn đầu.

## 6) Success metrics (MVP)

- Lookup response time p95 <= 2 giây cho truy vấn tiêu chuẩn.
- Tỷ lệ truy vấn trả về kết quả hợp lệ >= 80% trên khu vực đã nạp dữ liệu.
- Tỷ lệ thao tác tra cứu thành công ngay lần đầu (không lỗi người dùng) >= 90%.
- Thời gian onboard dataset mới (DWG/PDF/Raster đến tra cứu được) <= 1 ngày làm việc.

## 7) Product risks

- Chất lượng dữ liệu nguồn không đồng nhất theo địa phương.
- Bản đồ scan kém chất lượng gây sai số georeference.
- Ký hiệu và màu sắc có thể không hoàn toàn đồng nhất giữa nguồn dữ liệu.

## 8) Non-functional priorities

- Ưu tiên code đơn giản, dễ bảo trì cho 1 người vận hành.
- Tách module rõ ràng bằng dependency injection ở mức vừa đủ.
- Mọi kết quả trả về cần kèm metadata nguồn và thời điểm cập nhật.
- Tách riêng `prompt` và `process` cho AI local service (Qwen/Gemma), không gắn chặt business logic vào model.

## 9) Phase 2 direction (preview)

Sau khi MVP ổn định:

- Crawl listing/chào bán theo chu kỳ.
- Nhóm các tin cùng sản phẩm qua thời gian.
- Theo dõi lịch sử biến động giá và trạng thái tin.
