# Auth Service (port 8001)

Register / login with JWT access + refresh tokens. Issues a `refresh_token`
that can be exchanged for new access tokens via `/api/auth/refresh`.

## Endpoints
- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/refresh`
- `GET  /api/auth/me` (requires `Authorization: Bearer <access_token>`)

## Run
```bash
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```
