# Backend (Python)

Backend nay la loi xu ly cho he thong:

- Xu ly pipeline quy hoach (vectorize, georeference, classification).
- Cung cap spatial lookup API.
- Dong vai tro integration layer de goi AI local service (Qwen/Gemma) thong qua prompt/process.

## Suggested package layout

```text
backend/
├── app/
│   ├── main.py
│   └── services/
└── README.md
```

## First milestone

- Chay duoc API health check.
- Tao endpoint lookup mock theo `lat,lng`.
