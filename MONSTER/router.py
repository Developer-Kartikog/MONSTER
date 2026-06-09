def classify_task(prompt: str) -> str:
    p = prompt.lower()
    if any(k in p for k in ("python", "code", "script", "function")):
        return "code"
    if any(k in p for k in ("essay", "article", "long", "report")):
        return "longform"
    if any(k in p for k in ("summary", "tl;dr", "short", "quick")):
        return "summary"
    return "general"


def select_models(task_type: str, mode: str = "free"):
    # In free mode, use local only. In api mode, use heuristics.
    if mode == "free":
        return ["local"]
    # api mode
    if task_type == "code":
        return ["openai", "local"]
    if task_type == "longform":
        return ["claude", "openai"]
    if task_type == "summary":
        return ["gemini", "openai"]
    return ["openai", "claude", "gemini"]
