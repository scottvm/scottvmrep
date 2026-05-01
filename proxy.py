from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, JSONResponse
import httpx
import asyncio
import json
from typing import AsyncGenerator
import os

app = FastAPI(title="Cursor AI Proxy", description="HTTP proxy to help leverage more GPT/Claude models in Cursor")

# Configure your upstream providers here
# Example: Use a service like OpenRouter, Groq, Together.ai, etc. that supports many models
UPSTREAM_BASE_URL = os.getenv("UPSTREAM_BASE_URL", "https://api.openrouter.ai/api/v1")
UPSTREAM_API_KEY = os.getenv("UPSTREAM_API_KEY", "")

# Common headers to forward
FORWARD_HEADERS = {
    "content-type",
    "authorization",
    "accept",
    "user-agent",
    "x-request-id",
}

@app.get("/")
async def root():
    return {
        "status": "ok",
        "message": "Cursor AI Proxy is running. Configure Cursor to use http://localhost:8000 as your custom OpenAI-compatible endpoint.",
        "usage": "Set UPSTREAM_API_KEY and UPSTREAM_BASE_URL environment variables.",
        "example_env": "UPSTREAM_BASE_URL=https://api.openrouter.ai/api/v1 UPSTREAM_API_KEY=sk-or-... uvicorn proxy:app --reload"
    }

@app.get("/v1/models")
async def list_models():
    """Proxy /v1/models to upstream"""
    async with httpx.AsyncClient(timeout=30.0) as client:
        headers = {"Authorization": f"Bearer {UPSTREAM_API_KEY}"}
        try:
            resp = await client.get(f"{UPSTREAM_BASE_URL}/models", headers=headers)
            if resp.status_code == 200:
                return resp.json()
            return JSONResponse(status_code=resp.status_code, content=resp.json())
        except Exception as e:
            return JSONResponse(status_code=500, content={"error": str(e)})

async def proxy_stream(request: Request, path: str):
    """Generic proxy for chat completions with streaming support"""
    body = await request.body()
    headers = {k: v for k, v in request.headers.items() if k.lower() in FORWARD_HEADERS or k.lower().startswith("x-")}
    
    if UPSTREAM_API_KEY:
        headers["Authorization"] = f"Bearer {UPSTREAM_API_KEY}"
    
    # Ensure we're using the correct upstream
    url = f"{UPSTREAM_BASE_URL.rstrip('/')}/{path.lstrip('/')}"
    
    async with httpx.AsyncClient(timeout=httpx.Timeout(120.0)) as client:
        try:
            resp = await client.post(
                url, 
                content=body,
                headers=headers,
                stream=True
            )
            
            if resp.status_code != 200:
                error_content = await resp.aread()
                try:
                    error_json = json.loads(error_content)
                    return JSONResponse(status_code=resp.status_code, content=error_json)
                except:
                    return JSONResponse(status_code=resp.status_code, content={"error": error_content.decode()})
            
            async def stream_generator() -> AsyncGenerator[bytes, None]:
                async for chunk in resp.aiter_bytes():
                    yield chunk
            
            return StreamingResponse(
                stream_generator(),
                media_type="text/event-stream",
                headers={
                    "content-type": "text/event-stream",
                    "cache-control": "no-cache",
                    "connection": "keep-alive",
                    "x-accel-buffering": "no",
                }
            )
            
        except httpx.RequestError as e:
            return JSONResponse(status_code=502, content={"error": f"Upstream error: {str(e)}"})
        except Exception as e:
            return JSONResponse(status_code=500, content={"error": str(e)})

@app.post("/v1/chat/completions")
async def chat_completions(request: Request):
    return await proxy_stream(request, "chat/completions")

@app.post("/v1/completions")
async def completions(request: Request):
    return await proxy_stream(request, "completions")

@app.get("/health")
async def health():
    return {"status": "healthy", "proxy": "cursor-ai-proxy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
