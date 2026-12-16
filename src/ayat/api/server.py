"""FastAPI backend server, OpenJarvis-compatible API endpoints, Control Center settings, and web dashboard for AYAT."""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
import platform
import psutil
import shutil
import json
from pathlib import Path

app = FastAPI(title="AYAT Personal Intelligence", version="0.1.0")

def load_json_config(filename: str) -> dict:
    path = Path("configs") / filename
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}

@app.get("/", response_class=HTMLResponse)
def dashboard():
    mem = psutil.virtual_memory()
    disk = shutil.disk_usage(".")
    persona = load_json_config("ayat_persona.json")
    persona_name = persona.get("persona", {}).get("name", "Ayat")
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>AYAT — Personal Intelligence Control Center</title>
        <style>
            :root {{
                --bg: #06120e;
                --card-bg: #0d231b;
                --accent: #d4af37;
                --text: #e0f2ec;
                --text-muted: #8fa89b;
            }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                background-color: var(--bg);
                color: var(--text);
                margin: 0;
                padding: 40px;
            }}
            .container {{
                max-width: 1000px;
                margin: 0 auto;
            }}
            header {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                border-bottom: 2px solid var(--accent);
                padding-bottom: 20px;
                margin-bottom: 30px;
            }}
            h1 {{
                margin: 0;
                color: var(--accent);
                font-size: 28px;
                letter-spacing: 1px;
            }}
            .tag {{
                background: rgba(212, 175, 55, 0.15);
                color: var(--accent);
                padding: 6px 14px;
                border-radius: 20px;
                font-size: 13px;
                font-weight: 600;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .card {{
                background-color: var(--card-bg);
                border: 1px solid rgba(212, 175, 55, 0.2);
                border-radius: 12px;
                padding: 24px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.4);
            }}
            .card h3 {{
                margin-top: 0;
                color: var(--accent);
                font-size: 18px;
            }}
            .metric {{
                font-size: 24px;
                font-weight: bold;
                margin: 10px 0 0 0;
            }}
            .status-ok {{
                color: #4ade80;
            }}
            footer {{
                text-align: center;
                color: var(--text-muted);
                font-size: 13px;
                margin-top: 50px;
                border-top: 1px solid rgba(255,255,255,0.05);
                padding-top: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <div>
                    <h1>AYAT — Personal Intelligence</h1>
                    <p style="margin: 5px 0 0 0; color: var(--text-muted);">Super Genius Edition &bull; Made by Tarik &bull; 125 Control Center Settings</p>
                </div>
                <div class="tag">ACTIVE &bull; {persona_name.upper()}</div>
            </header>

            <div class="grid">
                <div class="card">
                    <h3>System Health</h3>
                    <p style="margin: 5px 0 0 0; color: var(--text-muted);">OS: {platform.system()} {platform.release()}</p>
                    <p class="metric status-ok">Operational</p>
                </div>
                <div class="card">
                    <h3>Memory Usage</h3>
                    <p style="margin: 5px 0 0 0; color: var(--text-muted);">Total: {mem.total // (1024*1024)} MB</p>
                    <p class="metric">{mem.percent}% Used</p>
                </div>
                <div class="card">
                    <h3>Disk Space</h3>
                    <p style="margin: 5px 0 0 0; color: var(--text-muted);">Total: {disk.total // (1024*1024*1024)} GB</p>
                    <p class="metric">{disk.free // (1024*1024*1024)} GB Free</p>
                </div>
            </div>

            <div class="card">
                <h3>Companion Persona & Control Center</h3>
                <p><strong>Companion:</strong> {persona_name} (Affectionate Indian Muslim-inspired feminine AI companion for Tarik Islam)</p>
                <p><strong>Languages:</strong> Hinglish, Urdu (Spoken) / English (UI)</p>
                <p><strong>Control Center:</strong> 125 Configurable Settings across 8 Categories active</p>
            </div>

            <footer>
                AYAT-new-personal &bull; Prepared for Tarik Islam &bull; 2026
            </footer>
        </div>
    </body>
    </html>
    """

@app.get("/v1/health")
def health():
    return {"status": "healthy", "service": "ayat-runtime"}

@app.get("/v1/settings/catalog")
def get_settings_catalog():
    return load_json_config("settings_catalog.json")

@app.get("/v1/persona")
def get_persona():
    return load_json_config("ayat_persona.json")

@app.get("/api/models")
@app.get("/v1/models")
def list_models():
    return {
        "object": "list",
        "data": [
            {
                "id": "ayat-local-brain",
                "object": "model",
                "owned_by": "ayat",
                "permission": []
            },
            {
                "id": "omniroute-free",
                "object": "model",
                "owned_by": "ayat",
                "permission": []
            }
        ]
    }

@app.get("/api/config")
def api_config():
    return {
        "status": "connected",
        "backend": "ayat-personal-intelligence",
        "version": "0.1.0",
        "edition": "Super Genius Edition"
    }

@app.post("/api/chat")
@app.post("/v1/chat/completions")
async def chat_completions(request: Request):
    body = await request.json()
    messages = body.get("messages", [])
    user_msg = messages[-1].get("content", "Hello") if messages else "Hello"

    reply = f"Namaste Tarik! Main Ayat hoon. I received: '{user_msg}'. All systems running locally with zero additional cost."

    if body.get("stream", False):
        async def event_generator():
            chunk_data = {
                "id": "chatcmpl-ayat",
                "object": "chat.completion.chunk",
                "choices": [{"index": 0, "delta": {"content": reply}, "finish_reason": "stop"}]
            }
            yield f"data: {json.dumps(chunk_data)}\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(event_generator(), media_type="text/event-stream")

    return {
        "id": "chatcmpl-ayat",
        "object": "chat.completion",
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": reply
            },
            "finish_reason": "stop"
        }]
    }
