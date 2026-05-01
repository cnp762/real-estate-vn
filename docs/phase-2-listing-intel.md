# Phase 2 - Listing Timeline Intelligence

## Mục tiêu

Thu thập dữ liệu niêm yết/chào bán theo thời gian, nhận diện các tin thuộc cùng một bất động sản, và dựng lịch sử biến động giá/trạng thái.

## Nguyên tắc triển khai

- Không overtech: bắt đầu từ pipeline theo lô (batch) theo lịch.
- Tập trung độ ổn định dữ liệu trước khi tối ưu realtime.
- Dùng rule-based matching trước, chỉ thêm ML nếu thật sự cần.

## 1) Data flow

```mermaid
flowchart LR
  sourceSites[ListingSources] --> crawlJob[CrawlBatchJob]
  crawlJob --> normalizeJob[NormalizeAndStandardize]
  normalizeJob --> dedupJob[DuplicateAndEntityMatch]
  dedupJob --> timelineStore[ListingTimelineStore]
  timelineStore --> queryApi[ListingInsightAPI]
  queryApi --> tgDelivery[TelegramDelivery]
```

## 2) Crawl and normalize

`ingestion` module xử lý:

- Lấy các trường cơ bản: tiêu đề, giá, diện tích, địa chỉ, mô tả, ảnh, thời gian đăng/cập nhật.
- Chuẩn hóa:
  - Giá về numeric + currency.
  - Diện tích về m2.
  - Địa chỉ tách tỉnh/quận/phường nếu có thể.
  - Sinh `content_hash` cho mô tả đã làm sạch.

## 3) Matching strategy (same-property detection)

Thứ tự ưu tiên:

1. Hard match:
   - Cùng tọa độ gần nhau (hoặc cùng geocode điểm).
   - Chênh diện tích nhỏ (ví dụ <= 5%).
   - Similarity tiêu đề/mô tả cao.
2. Soft match:
   - Cùng khu vực + cùng phân khúc diện tích + ảnh tương đồng.

Entity key đề xuất:

- `property_entity_id`: ID đại diện cho cùng một tài sản qua nhiều listing.
- `listing_event_id`: mỗi lần tin xuất hiện/cập nhật là một event mới.

## 4) Storage model

Bảng tối thiểu:

- `listing_raw`:
  - `source_site`
  - `source_listing_id`
  - `crawled_at`
  - `payload_json`
- `listing_curated`:
  - `listing_id`
  - `property_entity_id`
  - `price`
  - `area_m2`
  - `lat`
  - `lng`
  - `status` (active/inactive/removed)
  - `snapshot_at`
- `property_timeline_events`:
  - `property_entity_id`
  - `event_type` (new_listing/price_change/status_change/content_change)
  - `old_value`
  - `new_value`
  - `event_at`

## 5) API outputs (future)

Các endpoint ưu tiên:

- `GET /property/{entityId}/timeline`
- `GET /search/listings?bbox=...&filters=...`
- `GET /property/{entityId}/latest`

Insight tối thiểu:

- Lịch sử tăng/giảm giá.
- Tần suất thay đổi nội dung tin.
- Trạng thái còn bán/rút tin theo thời gian.

Kênh trả kết quả ưu tiên:

- Telegram message/command response.
- File export (KML/CSV) để kiểm tra nhanh trên Google ecosystem khi cần.

## 6) Ready-to-extend checklist

- Có thể crawl ít nhất 1-2 nguồn ở mức ổn định.
- Có logic gộp tin trùng rule-based chạy được.
- Có timeline event cho từng `property_entity_id`.
- Không ảnh hưởng kiến trúc Phase 1.
