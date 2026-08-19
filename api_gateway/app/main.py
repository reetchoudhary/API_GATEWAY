from fastapi import FastAPI, Request
from .proxy import forward_request

app = FastAPI()

# Backend Django URL
BACKEND_URL = "http://192.168.1.58:8003/"


@app.get("/health")
async def health():
    return {"status": "ok"}


# Proxy for /api and /api/*
@app.api_route("/api/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])
async def proxy_path(full_path: str, request: Request):
    path = f"/api/{full_path}"
    print(f"Proxying request to backend: {path}")
    return await forward_request(request, path, BACKEND_URL)


@app.api_route("/api", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])
async def proxy_root(request: Request):
    print(f"Proxying request to backend: /api")
    return await forward_request(request, "/api", BACKEND_URL)
