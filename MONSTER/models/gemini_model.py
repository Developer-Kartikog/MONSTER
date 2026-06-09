from google import genai
from config import GEMINI_API_KEY
import asyncio

client = genai.Client(api_key=GEMINI_API_KEY)

async def generate(prompt: str):
    response = await asyncio.to_thread(
        client.models.generate_content,
        model="gemini-1.5-pro",  # adjust if needed
        contents=prompt,
    )

    return response.text
