import httpx
from fastapi import Request, Response

HOP_BY_HOP_HEADERS = {"connection", "keep-alive", "proxy-authenticate", "proxy-authorization", "te", "trailers", "transfer-encoding", "upgrade"}

async def forward_request(request: Request, path: str, backend_url: str) -> Response:
    """Forward the incoming FastAPI Request to the backend and return a FastAPI Response.

    This is intentionally simple for learning purposes.
    """
    url = backend_url.rstrip("/") + path
    params = dict(request.query_params)
    print(f"Forwarding request to backend: {url} with params: {params}")

    # Forward only a few basic headers to keep things simple
    headers = {}
    for k, v in request.headers.items():
        kl = k.lower()
        if kl in ("content-type", "accept", "authorization", "user-agent"):
            headers[k] = v

    body = await request.body()
    print(body)

    async with httpx.AsyncClient() as client:
        try:
            resp = await client.request(
                method=request.method,
                url=url,
                params=params,
                content=body if body else None,
                headers=headers,
                timeout=10.0,
            )
            print(f"Received response from backend: {resp.text} with headers: {resp.headers}")
        except httpx.RequestError:
            return Response(content='{"error":"backend unavailable"}', status_code=502, media_type="application/json")

    # Filter out hop-by-hop headers before sending back to the client
    response_headers = {k: v for k, v in resp.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS}
    media_type = resp.headers.get("content-type")
    return Response(content=resp.content, status_code=resp.status_code, headers=response_headers, media_type=media_type)
