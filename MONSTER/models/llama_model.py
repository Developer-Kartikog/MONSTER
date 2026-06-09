import asyncio
import httpx
from config import LLAMA_ENDPOINT

def _has_endpoint():
    return bool(LLAMA_ENDPOINT)

async def generate(prompt: str):
    if not _has_endpoint():
        return "[llama-disabled] No LLAMA_ENDPOINT configured."
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(LLAMA_ENDPOINT, json={"model": "llama3", "prompt": prompt})
            j = r.json()
            return j.get("response") or j.get("text") or str(j)
    except Exception as e:
        return f"[llama-error] {str(e)}"
