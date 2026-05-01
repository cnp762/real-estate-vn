# Backlog MVP - Real Estate Lookup

Backlog này ưu tiên cho solo builder, tập trung ship nhanh Phase 1 và giữ Phase 2 ở mức sẵn sàng mở rộng.

## Epic 1 - Project foundation

### P0

- [ ] Tạo skeleton cho `backend` và `interfaces/telegram`.
- [ ] Thiết lập chuẩn cấu hình môi trường (dev local tối giản).
- [ ] Định nghĩa conventions code: naming, module boundaries, DI interfaces.
- [ ] Tạo thư mục `prompts` và quy ước prompt/process cho AI local service (Qwen/Gemma).

### P1

- [ ] Viết script run pipeline theo từng bước (`vectorize`, `georeference`, `classification`).

## Epic 2 - Planning data ingestion and normalization

### P0

- [ ] Ingest DWG/DXF bằng `ogr2ogr` và export lớp cần thiết.
- [ ] Georeference PDF/Raster về WGS84.
- [ ] Chuẩn hóa schema dữ liệu quy hoạch và nạp vào PostGIS.

### P1

- [ ] Mapping mã loại đất từ màu/pattern cho tập dữ liệu đầu tiên.
- [ ] Cơ chế ghi metadata nguồn và thời điểm xử lý.

## Epic 3 - Spatial lookup API

### P0

- [ ] Thiết kế endpoint lookup theo `lat/lng`.
- [ ] Point-in-polygon query với PostGIS.
- [ ] Trả payload gồm `land_use_code`, `confidence_level`, `source_name`, `updated_at`.

### P1

- [ ] Endpoint health check và API docs ngắn.

## Epic 4 - Map UI MVP

### P0

- [ ] Telegram bot nhận tọa độ hoặc Google Maps link.
- [ ] Telegram bot gọi lookup API và trả summary kết quả quy hoạch.
- [ ] Xuất lớp dữ liệu KML để mở trên Google My Maps/Earth.

### P1

- [ ] Mini App proof-of-concept (tùy chọn) khi cần map tương tác trực tiếp trong Telegram.

## Epic 5 - Phase 2 readiness (listing intelligence)

### P1

- [ ] Định nghĩa schema `listing_raw`, `listing_curated`, `property_timeline_events`.
- [ ] Tạo skeleton job crawl theo batch cho 1 nguồn mẫu.
- [ ] Rule-based duplicate matching ở mức tối thiểu.

## Sprint suggestion

## Sprint 1 (1-2 tuần)

- Hoàn thành Epic 1 + phần P0 của Epic 2.
- Kết quả: có dataset quy hoạch đầu tiên nạp được vào PostGIS.

## Sprint 2 (1-2 tuần)

- Hoàn thành Epic 3 + phần P0 của Epic 4.
- Kết quả: người dùng tra cứu được qua Telegram và xem lớp dữ liệu qua KML.

## Sprint 3 (1 tuần)

- Hoàn thiện phần P1 còn lại của Phase 1.
- Dựng skeleton Phase 2 readiness (Epic 5).

## Definition of ready cho coding sprint đầu

- Có ít nhất 1 bộ dữ liệu DWG và 1 bộ PDF/Raster để test.
- Chốt schema PostGIS tối thiểu và format API response.
- Chốt stack backend + Telegram interface cụ thể để bắt đầu code.
