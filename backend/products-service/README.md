# Products Service (port 8002)

Stores the Nike catalog (imported from `api-proxy-service`) and serves
search / detail / categories / featured endpoints to the frontend.

## Endpoints
- `GET /api/products` — search & filter (`q`, `category_id`, `min_price`, `max_price`, `sort`, `page`)
- `GET /api/products/featured?limit=8`
- `GET /api/products/categories`
- `GET /api/products/{id}`

## Run
```bash
uv sync
uv run import-catalog        # pull catalog from the proxy into local DB
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8002
```
