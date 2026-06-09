async def evaluate_responses(responses: dict) -> str:
    """
    Very small arbiter: pick the most complete-looking answer.
    You can replace with a critic model later.
    """
    # filter errors and disabled messages
    cand = {k: v for k, v in responses.items() if not str(v).startswith("[") or "disabled" not in str(v)}
    if not cand:
        # just return the first response (even if disabled/error)
        return next(iter(responses.values()))
    # choose the longest non-error answer
    best = max(cand.items(), key=lambda kv: len(str(kv[1])))
    return best[1]
