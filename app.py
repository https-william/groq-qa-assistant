"""FastAPI Web Server for the Multi-Provider Question and Answer Workspace."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from qa_service import AVAILABLE_MODELS, PROVIDERS, STYLE_PROMPTS, ask_groq

load_dotenv()

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"

app = FastAPI(
    title="AI Question & Answer Workspace",
    description="CSC 331 AI Project 2: Multi-provider LLM Q&A workspace supporting Groq, OpenAI, Gemini, OpenRouter, and custom keys.",
    version="2.0.0",
)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=4000)
    provider: str = "groq"
    model: str = AVAILABLE_MODELS[0]
    style: str = "balanced"
    api_key: Optional[str] = None
    custom_base_url: Optional[str] = None
    history: list[dict[str, str]] = Field(default_factory=list)


@app.get("/")
def serve_home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/health")
def health() -> dict[str, object]:
    return {
        "status": "ok",
        "api_key_configured": bool(os.getenv("GROQ_API_KEY", "").strip()),
        "models": AVAILABLE_MODELS,
        "providers": PROVIDERS,
        "styles": list(STYLE_PROMPTS.keys()),
    }


@app.post("/api/ask")
def handle_question(req: QuestionRequest) -> dict[str, object]:
    try:
        return ask_groq(
            question=req.question,
            model=req.model,
            style=req.style,
            api_key=req.api_key,
            history=req.history,
            provider=req.provider,
            custom_base_url=req.custom_base_url,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8002, reload=False)
