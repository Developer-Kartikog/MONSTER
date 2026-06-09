import asyncio
from config import ANTHROPIC_API_KEY

def _has_key():
    return bool(ANTHROPIC_API_KEY)

async def generate(prompt: str):
    if not _has_key():
        return "[claude-disabled] No Anthropic key configured."
    try:
        import anthropic
        client = anthropic.Client(api_key=ANTHROPIC_API_KEY)
        def call():
            resp = client.create_completion(
                model="claude-opus-4",
                prompt=prompt,
                max_tokens_to_sample=512
            )
            return getattr(resp, "completion", str(resp))
        return await asyncio.to_thread(call)
    except Exception as e:
        return f"[claude-error] {str(e)}"
