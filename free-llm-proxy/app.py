# Free LLM failover proxy (OpenAI-compatible). Tries providers in order; on 401/402/429/5xx moves to the next.
import os, json, time, httpx
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, StreamingResponse

PROXY_KEY = os.environ.get("PROXY_KEY", "")
PROVIDERS = [
    # name, base, key env, default model ("auto" = pick from /models)
    ("gemini", "https://generativelanguage.googleapis.com/v1beta/openai", "GEMINI_API_KEY", os.environ.get("GEMINI_MODEL", "gemini-flash-lite-latest")),
    ("groq", "https://api.groq.com/openai/v1", "GROQ_API_KEY", os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")),
    ("openrouter", "https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", os.environ.get("OPENROUTER_MODEL", "openrouter/free")),
    ("kilo", "https://ai-gateway.kilo.ai/api/v1", "KILO_API_KEY", os.environ.get("KILO_MODEL", "kilo-auto/free")),
    ("blockrun", "https://blockrun.ai/api/v1", None, os.environ.get("BLOCKRUN_MODEL", "nvidia/nemotron-3-super-120b")),
]
_auto = {}
app = FastAPI()

def key_for(env):
    return "free" if env is None else os.environ.get(env, "")

async def pick_model(c, name, base, key, model):
    if model != "auto":
        return model
    if name in _auto:
        return _auto[name]
    r = await c.get(f"{base}/models", headers={"Authorization": f"Bearer {key}"})
    ids = [m["id"] for m in r.json().get("data", [])]
    pref = [i for i in ids if "llama" in i and "70b" in i] or [i for i in ids if "llama" in i] or ids
    _auto[name] = pref[0]
    return pref[0]

def check(req):
    if PROXY_KEY and req.headers.get("authorization", "") != f"Bearer {PROXY_KEY}":
        raise HTTPException(401, "bad proxy key")

@app.get("/")
def root():
    return {"ok": True, "providers": [p[0] for p in PROVIDERS if p[2] is None or os.environ.get(p[2])]}

@app.get("/v1/models")
def models(request: Request):
    check(request)
    return {"object": "list", "data": [{"id": "free-auto", "object": "model", "owned_by": "proxy"}]}

@app.post("/v1/chat/completions")
async def chat(request: Request):
    check(request)
    body = await request.json()
    stream = bool(body.get("stream"))
    errors = []
    c = httpx.AsyncClient(timeout=httpx.Timeout(120, connect=10))
    for name, base, env, model in PROVIDERS:
        key = key_for(env)
        if not key:
            continue
        try:
            m = await pick_model(c, name, base, key, model)
            payload = dict(body, model=m)
            hdr = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
            req = c.build_request("POST", f"{base}/chat/completions", json=payload, headers=hdr)
            r = await c.send(req, stream=True)
            if r.status_code != 200:
                txt = (await r.aread())[:200]
                await r.aclose()
                errors.append(f"{name}:{r.status_code}:{txt!r}")
                continue
            if stream:
                async def gen(r=r):
                    try:
                        async for chunk in r.aiter_raw():
                            yield chunk
                    finally:
                        await r.aclose(); await c.aclose()
                return StreamingResponse(gen(), media_type="text/event-stream", headers={"X-Provider": name})
            data = json.loads(await r.aread()); await r.aclose(); await c.aclose()
            return JSONResponse(data, headers={"X-Provider": name})
        except Exception as e:
            errors.append(f"{name}:{type(e).__name__}")
    await c.aclose()
    return JSONResponse({"error": {"message": "all providers failed", "details": errors}}, status_code=502)
