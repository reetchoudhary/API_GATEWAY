# Simple API Gateway (Phase 1)

This is a minimal, educational API Gateway implemented with FastAPI. It acts as a simple reverse proxy that forwards requests to an existing Django REST backend running on localhost:8000.

Overview

- FastAPI app listens on port 9000 and forwards matching requests to the Django backend on port 8000.
- Only basic forwarding is implemented (GET/POST, query params, body, some headers).

Project structure

api_gateway/
  app/
    main.py        # FastAPI application and routes
    proxy.py       # forwarding helper (httpx)
  requirements.txt
  README.md
  docs/

How to install

1. Create a virtualenv and activate it.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

How to run the gateway

```bash
uvicorn api_gateway.app.main:app --host 0.0.0.0 --port 9000 --reload
```

How to run Django (example)

From your Django project directory:

```bash
python manage.py runserver 8000
```

Testing the gateway

Forward a request to the gateway; it will proxy to Django and return the response.

Example curl request

```bash
curl -X POST "http://localhost:9000/api/login" -H "Content-Type: application/json" -d '{"username":"user","password":"pass"}'
```

Example response (proxied from Django)

```
{ "token": "..." }
```

Notes

- This is intentionally simple and not production-ready.
- No authentication, rate-limiting, or persistence is implemented in Phase 1.


<!-- done Phase1 -->