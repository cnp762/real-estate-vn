# Telegram Bot Contract (MVP)

## 1) Input payload types

- Text command:
  - `/lookup <lat>,<lng>`
  - `/lookup <google_maps_link>`
- Shared location:
  - Telegram location object (`latitude`, `longitude`)

## 2) Normalized request

```json
{
  "type": "lookup",
  "query_point": {
    "lat": 10.776,
    "lng": 106.701
  },
  "source": "telegram"
}
```

## 3) Backend response shape

```json
{
  "query_point": { "lat": 10.776, "lng": 106.701 },
  "matches": [
    {
      "land_use_code": "ODT",
      "confidence_level": "high",
      "source_name": "QH_PhanKhu_A1",
      "updated_at": "2026-05-01T00:00:00Z"
    }
  ]
}
```

## 4) Telegram output message template

- `Vi tri: <lat>, <lng>`
- `Loai quy hoach: <land_use_code>`
- `Do tin cay: <confidence_level>`
- `Nguon du lieu: <source_name>`
- `Cap nhat: <updated_at>`
