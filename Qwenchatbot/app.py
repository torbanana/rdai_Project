from fastapi import FastAPI
from fastapi.responses import FileResponse
import os, requests

app = FastAPI()

@app.get("/")
def home():
    # serve the HTML chat UI
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))

@app.get("/ask")
def ask(prompt: str):
    try:
        r = requests.post(
            "http://ollama:11434/api/generate",
            json={"prompt": prompt, "stream": False, "model": "qwen3:1.7b"},
            timeout=20
        )
        r.raise_for_status()

        data = r.json()
        text = data.get("response") or data.get("output") or "(no reply from model)"
        return {"response": text}

    except Exception as e:
        return {"response": f"Error: {e}"}

