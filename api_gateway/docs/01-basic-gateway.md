# Basic Gateway (Phase 1)

This document explains the simple gateway implementation in plain language.

What is an API Gateway?

- A gateway sits between clients and backend services and forwards requests.

Why create one?

- To learn how request forwarding and proxying work.

Architecture (ASCII)

Client
  |
  v
Gateway :9000
  |
  v
Django :8000
  |
  v
Gateway :9000
  |
  v
Client

Request flow (simple)

1. Client sends a request to `http://localhost:9000/api/...`.
2. Gateway receives the request and forwards it to `http://localhost:8000/api/...` including query params, body, and basic headers.
3. Django processes the request and returns a response.
4. Gateway returns the same response to the client.

Files to look at

- `app/main.py` — FastAPI routes (`/health` and `/api` proxy).
- `app/proxy.py` — forwarding logic using `httpx`.

That's it for Phase 1 — simple and focused.
