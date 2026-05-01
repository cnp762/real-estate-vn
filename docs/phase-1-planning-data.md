# Phase 1 - Planning Data Pipeline

## Mục tiêu

Chuẩn hóa dữ liệu quy hoạch từ nhiều định dạng về một kho dữ liệu không gian thống nhất để tra cứu theo tọa độ WGS84 (Google Maps).

## 1) Input sources

- DWG/DXF: nguồn vector kỹ thuật.
- PDF quy hoạch (vector hoặc scan).
- Ảnh raster (PNG/JPG/TIFF) chụp hoặc xuất từ tài liệu.

## 2) End-to-end flow

```mermaid
flowchart LR
  rawInput[RawInputs] --> normalizeInput[FormatNormalize]
  normalizeInput --> vectorPath[DWG_DXF_Vectorize]
  normalizeInput --> rasterPath[PDF_RasterGeoreference]
  vectorPath --> semanticMap[LandTypeSemanticMapping]
  rasterPath --> semanticMap
  semanticMap --> spatialStore[PostGISCuratedLayers]
  spatialStore --> lookupApi[SpatialLookupAPI]
  lookupApi --> tgBot[TelegramBotInterface]
  lookupApi --> kmlExport[KMLExport]
```

## 3) Processing modules

### 3.1 Vectorize (`processing/vectorize`)

Nhiệm vụ:

- Dùng `ogr2ogr` để trích xuất thực thể từ DWG/DXF.
- Lọc layer bằng SQL theo danh mục cần dùng (ranh giới, loại đất, ký hiệu).
- Chuẩn hóa field về schema chung.

Output:

- GeoJSON/GeoPackage tạm (`raw`).
- Lớp vector đã chuẩn hóa (`curated`).

### 3.2 Georeference (`processing/georeference`)

Nhiệm vụ:

- Phát hiện khung bản đồ/GCP bằng OpenCV.
- OCR tọa độ viền bản đồ bằng Tesseract.
- Dùng `gdal_translate` + `gdalwarp` để nắn chỉnh về WGS84.

Output:

- Raster đã gắn hệ tọa độ.
- Metadata sai số ước lượng (RMSE hoặc proxy sai số).

### 3.3 Classification (`processing/classification`)

Nhiệm vụ:

- Chuyển ảnh sang HSV để nhận diện lớp màu.
- Nhận diện hatch/pattern bằng Hough hoặc texture descriptor đơn giản.
- Ánh xạ màu/pattern -> mã loại đất theo taxonomy nội bộ.

Output:

- Polygon/layer đã gắn nhãn loại đất.
- Confidence score theo từng vùng (mức đơn giản: high/medium/low).

## 4) Spatial model (PostGIS)

Schema tối thiểu:

- `planning_layers`:
  - `id`
  - `source_id`
  - `land_use_code` (ODT, CLN, ...)
  - `geometry` (MULTIPOLYGON, SRID 4326)
  - `confidence_level`
  - `effective_date`
  - `ingested_at`
- `planning_sources`:
  - `id`
  - `source_type` (dwg/pdf/raster)
  - `source_name`
  - `source_path`
  - `processed_at`

Chỉ mục bắt buộc:

- `GIST(geometry)` cho lookup không gian.
- `BTREE(land_use_code)` để lọc nhanh.

## 5) Lookup service (`backend`)

Input:

- `lat`, `lng` (WGS84).

Xử lý:

1. Tạo point geometry.
2. Spatial join / point-in-polygon với `planning_layers`.
3. Trả lớp quy hoạch phù hợp + metadata nguồn.

Output JSON mẫu:

```json
{
  "query_point": { "lat": 10.776, "lng": 106.701 },
  "matches": [
    {
      "land_use_code": "ODT",
      "confidence_level": "high",
      "source_name": "QH_PhanKhu_A1",
      "updated_at": "2026-04-28T00:00:00Z"
    }
  ]
}
```

## 6) Frontend map (`web-gis/frontend`)

Không bắt buộc ở giai đoạn MVP hiện tại. Thay vào đó dùng:

- Telegram làm control UI.
- Xuất KML để mở qua Google My Maps/Google Earth.
- Mini App chỉ triển khai khi cần tương tác map sâu hơn.

## 7) Dependency injection design (pragmatic)

Áp dụng DI mức module:

- `SourceReader` (DWG/PDF/Raster reader)
- `GeoreferenceService`
- `ClassificationService`
- `SpatialQueryService`
- `TelegramControlService`
- `KmlExportService`

Mỗi service có interface đơn giản và 1 implementation mặc định ở MVP. Cách này giữ code sạch mà không tạo framework phức tạp.

## 8) Definition of done cho Phase 1

- Nạp được tối thiểu 1 bộ dữ liệu DWG và 1 bộ PDF/Raster.
- Query theo tọa độ trả đúng định dạng API đã chốt.
- Telegram nhận tọa độ/link và trả kết quả tra cứu đúng định dạng.
- Xuất được KML từ dữ liệu curated để mở với Google My Maps/Earth.
- Có script chạy pipeline rõ ràng theo từng bước.
