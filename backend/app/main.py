from fastapi import FastAPI, Query

app = FastAPI(title="Real Estate Lookup Backend", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/lookup")
def lookup(lat: float = Query(...), lng: float = Query(...)) -> dict:
    # Placeholder response; real implementation will query PostGIS.
    return {
        "query_point": {"lat": lat, "lng": lng},
        "matches": [],
        "note": "lookup stub - wire SpatialQueryService next",
    }
