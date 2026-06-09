import asyncio
from config import OPENAI_API_KEY

# Functions here only used if OPENAI_API_KEY is set and MODE != "free"
def _has_openai_key():
    return bool(OPENAI_API_KEY)

# Support both new and old OpenAI SDKs.
try:
    # new-style
    from openai import OpenAI as OpenAIClient

    def create_client():
        return OpenAIClient(api_key=OPENAI_API_KEY)

    _sdk_style = "new"
except Exception:
    import openai as old_openai  # type: ignore
    _sdk_style = "old"

    def create_client():
        old_openai.api_key = OPENAI_API_KEY
        return old_openai


async def generate(prompt: str):
    if not _has_openai_key():
        return "[openai-disabled] No API key configured."

    if _sdk_style == "new":
        client = create_client()
        # run sync in thread
        def call():
            resp = client.chat.completions.create(
                model="gpt-4o-mini",  # change as you have access
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            # defensive return
            try:
                return resp.choices[0].message.content
            except Exception:
                return str(resp)

        return await asyncio.to_thread(call)
    else:
        client = create_client()
        def call_old():
            resp = client.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
            )
            return resp["choices"][0]["message"]["content"]
        return await asyncio.to_thread(call_old)
