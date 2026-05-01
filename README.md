# Real Estate Lookup

Workspace này dùng để lên ý tưởng và chuẩn bị triển khai sản phẩm tra cứu thông tin bất động sản, theo hướng solo builder, thực dụng và dễ bảo trì.

## Product vision

Xây hệ thống giúp người dùng tra cứu nhanh thông tin quy hoạch từ nhiều nguồn dữ liệu kỹ thuật (DWG, PDF, ảnh raster) bằng tọa độ Google Maps.

## Scope

- Phase 1 (MVP ưu tiên): xử lý dữ liệu quy hoạch đa nguồn và tra cứu theo vị trí.
- Phase 2 (ready to extend): thu thập và theo dõi listing/chào bán các sản phẩm tương đồng theo thời gian.

## Working principles

- Dependency injection vừa đủ để thay thế module dễ dàng.
- Clean code, module nhỏ, tên rõ nghĩa.
- Không over-engineer, ưu tiên giải quyết nhu cầu thực tế.
- Tài liệu ngắn gọn, ưu tiên tốc độ ship.

## Chosen interface strategy

- Telegram Bot là control UI chính:
  - nhận tọa độ, nhận Google Maps link, nhận command điều khiển pipeline.
  - trả kết quả tra cứu ngay trong chat.
- Backend Python là lõi xử lý:
  - pipeline DWG/PDF/Raster.
  - spatial query và chuẩn hóa dữ liệu.
  - khi cần AI rule, gọi service AI local (Qwen/Gemma) qua prompt + process layer.
- Map visualization output:
  - ưu tiên xuất KML cho Google My Maps/Google Earth.
  - Mini App là phương án mở rộng khi cần tương tác map sâu hơn.

## Suggested repository layout

```text
real-estate/
├── docs/
├── ingestion/
├── processing/
│   ├── georeference/
│   ├── vectorize/
│   └── classification/
├── database/
├── backend/
├── interfaces/
│   └── telegram/
├── prompts/
└── exports/
    └── kml/
```

## Documents

- `docs/product-brief.md`: bối cảnh sản phẩm, persona, use cases, KPI.
- `docs/phase-1-planning-data.md`: pipeline xử lý và tra cứu quy hoạch.
- `docs/phase-2-listing-intel.md`: chiến lược dữ liệu listing theo thời gian.
- `docs/backlog-mvp.md`: backlog theo epic/story với ưu tiên.
