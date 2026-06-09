from config import MODE
from . import local_model as local
# API modules are imported lazily inside main to avoid import-time errors.
MODEL_MAP = {
    "local": local.generate,
    # "openai", "claude", "gemini", "llama" will be registered conditionally in main.py
}
