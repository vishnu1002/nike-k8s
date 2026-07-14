# User Service (port 8003)

User profile, shipping information and favorites. Verifies the JWT issued by
`auth-service` (shared `JWT_SECRET`). Favorites resolve product details from
`products-service`.

## Endpoints (all require `Authorization: Bearer <access_token>`)
- `GET  /api/user/profile`
- `GET  /api/user/shipping`
- `PUT  /api/user/shipping`
- `GET  /api/user/favorites`
- `POST /api/user/favorites/{product_id}`
- `DELETE /api/user/favorites/{product_id}`

## Run
```bash
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8003
```
