import asyncio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from config import MODE
from models import MODEL_MAP
from router import classify_task, select_models
from evaluator import evaluate_responses

app = FastAPI(title="MONSTER AI Orchestrator")

# -----------------------------
# SIMPLE CHAT UI
# -----------------------------
@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>MONSTER AI</title>
        <style>
            body { font-family: Arial; background:#111; color:white; padding:40px; }
            textarea { width:100%; height:100px; background:#222; color:white; border:none; padding:10px; }
            button { padding:10px 20px; margin-top:10px; background:#00ff99; border:none; cursor:pointer; }
            #response { margin-top:20px; white-space:pre-wrap; background:#1a1a1a; padding:15px; }
        </style>
    </head>
    <body>
        <h1>MONSTER AI (Free Mode)</h1>
        <textarea id="prompt" placeholder="Type your message..."></textarea><br>
        <button onclick="send()">Send</button>
        <div id="response"></div>

        <script>
            async function send() {
                const prompt = document.getElementById("prompt").value;
                const res = await fetch("/ask", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({prompt: prompt, ensemble:false})
                });
                const data = await res.json();
                document.getElementById("response").innerText = data.response;
            }
        </script>
    </body>
    </html>
    """

# -----------------------------
# REQUEST MODEL
# -----------------------------
class AskRequest(BaseModel):
    prompt: str
    ensemble: bool = False

# -----------------------------
# ASK ENDPOINT
# -----------------------------
@app.post("/ask")
async def ask(req: AskRequest):

    if not req.prompt.strip():
        return {"error": "Prompt cannot be empty"}

    task_type = classify_task(req.prompt)
    selected_models = select_models(task_type, MODE)
    selected_models = [m for m in selected_models if m in MODEL_MAP]

    if not selected_models:
        selected_models = ["local"]

    async def safe_call(name, func):
        try:
            result = await asyncio.wait_for(func(req.prompt), timeout=20)
            return name, result
        except:
            return name, "[error]"

    tasks = [safe_call(name, MODEL_MAP[name]) for name in selected_models]
    results = await asyncio.gather(*tasks)
    responses = dict(results)

    if req.ensemble and len(responses) > 1:
        final = await evaluate_responses(responses)
    else:
        final = list(responses.values())[0]

    return {"response": final}
