# Cursor AI HTTP Proxy

This is a lightweight, OpenAI-compatible proxy server designed to help you leverage **more GPT, Claude, and other models** inside Cursor.

## Why use this proxy?

Cursor supports custom OpenAI-compatible endpoints. By routing through this proxy to services like:

- **OpenRouter** (best for Claude 3.5/4, GPT-4o, Gemini, Llama 3.1 405B, etc.)
- **Groq** (fast inference)
- **Together.ai**
- **Fireworks.ai**
- **DeepInfra**
- **Anthropic** (via compatible wrapper)

You can access **many more models** than Cursor's built-in providers.

## Quick Start

### 1. Install dependencies

```bash
pip install fastapi uvicorn httpx
```

### 2. Set environment variables

```bash
export UPSTREAM_BASE_URL="https://api.openrouter.ai/api/v1"
export UPSTREAM_API_KEY="sk-or-v1-XXXXXXXXXXXXXXXXXXXXXXXX"
```

Get your API key from:
- [OpenRouter](https://openrouter.ai/keys) (recommended - supports 100+ models including Claude 3.5 Sonnet, GPT-4o, etc.)
- Or any other OpenAI-compatible provider

### 3. Run the proxy

```bash
python proxy.py
```

Or with uvicorn:

```bash
uvicorn proxy:app --host 0.0.0.0 --port 8000 --reload
```

The server will run at **http://localhost:8000**

## Configure in Cursor

1. Open Cursor Settings (`Ctrl/Cmd + ,`)
2. Go to **AI Providers** or search for "Custom"
3. Add a **Custom OpenAI** provider:
   - **Base URL**: `http://localhost:8000/v1`
   - **API Key**: `anything` (or your real key if required by upstream)
4. Select models from the dropdown (they will be fetched from your upstream provider)

## Supported Features

- ✅ Full streaming support (`chat/completions`)
- ✅ Model listing (`/v1/models`)
- ✅ Compatible with Cursor's custom provider
- ✅ Simple header forwarding
- ✅ Error handling and timeouts

## Example: Using OpenRouter for Claude in Cursor

```bash
export UPSTREAM_BASE_URL="https://openrouter.ai/api/v1"
export UPSTREAM_API_KEY="sk-or-..."
python proxy.py
```

Then in Cursor, use models like:
- `anthropic/claude-3-5-sonnet-20241022`
- `openai/gpt-4o`
- `google/gemini-pro-1.5`
- `meta-llama/llama-3.1-405b-instruct`

## Customization

Edit `proxy.py` to:
- Add model name mapping
- Add rate limiting
- Support multiple upstreams
- Add authentication

## Security Notes

- This proxy is intended for **local development use**
- Never expose it publicly without proper auth
- Your API keys stay in environment variables

---

**Enjoy access to 100+ frontier models directly in Cursor!**

Built for Cursor Cloud Agent users.
