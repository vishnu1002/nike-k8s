# API Proxy Service (port 8000)

Fetches the **live** Nike India catalog API
(`https://www.nike.in/rest/appapi/V2/categories/products`) and returns a
trimmed payload containing only the fields the frontend / other services need.

## Endpoints
- `GET /health`
- `GET /api/nike/products?page=1` — trimmed catalog page (live)
- `GET /api/nike/categories` — sub-category navigation (live)

## Run
```bash
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
