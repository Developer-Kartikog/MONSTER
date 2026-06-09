import os
from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE", "free").lower()  # "free" or "api"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or None
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY") or None
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or None
LLAMA_ENDPOINT = os.getenv("LLAMA_ENDPOINT") or None
