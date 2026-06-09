import asyncio
import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"

async def generate(prompt: str):
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                OLLAMA_URL,
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                }
            )

            data = response.json()
            return data.get("response", "[no response]")
    except Exception as e:
        return f"[ollama-error] {str(e)}"
