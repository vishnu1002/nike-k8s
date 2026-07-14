# Cart Service (port 8004)

Per-user shopping cart: add, update, remove and view. Resolves product details
(and line totals) from `products-service`. Verifies the JWT from `auth-service`.

## Endpoints (all require `Authorization: Bearer <access_token>`)
- `GET    /api/cart`
- `POST   /api/cart`        `{"product_id": 1, "quantity": 1, "size": "10"}`
- `PUT    /api/cart/{item_id}`  `{"quantity": 2, "size": "10"}`
- `DELETE /api/cart/{item_id}`
- `DELETE /api/cart`        (clear cart)

## Run
```bash
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8004
```
