"""Groq LLM Client for the Question and Answer System."""

from __future__ import annotations

import os
import time
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

AVAILABLE_MODELS = [
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
]

STYLE_PROMPTS = {
    "balanced": (
        "You are a clear, accurate question-answering assistant. "
        "Answer the user's question directly in plain English with well-structured paragraphs."
    ),
    "concise": (
        "You are a concise assistant. Answer the user's question in 2 to 4 short sentences "
        "with no filler."
    ),
    "study_tutor": (
        "You are a university study tutor. Explain the answer clearly step by step "
        "and include one brief real-world example where helpful."
    ),
}


def ask_groq(
    question: str,
    model: str | None = None,
    style: str = "balanced",
    api_key: str | None = None,
    history: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Send a question (with optional prior turns) to the Groq Chat Completions API."""
    cleaned_question = question.strip()
    if not cleaned_question:
        raise ValueError("Question cannot be empty.")

    key = api_key or os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Copy .env.example to .env and add your Groq API key."
        )

    chosen_model = model or os.getenv("GROQ_MODEL", AVAILABLE_MODELS[0])
    if chosen_model not in AVAILABLE_MODELS:
        chosen_model = AVAILABLE_MODELS[0]

    system_prompt = STYLE_PROMPTS.get(style, STYLE_PROMPTS["balanced"])

    messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt}]
    if history:
        for turn in history[-6:]:
            role = turn.get("role", "")
            content = str(turn.get("content", "")).strip()
            if role in ("user", "assistant") and content:
                messages.append({"role": role, "content": content[:2000]})
    messages.append({"role": "user", "content": cleaned_question})

    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": chosen_model,
        "messages": messages,
        "temperature": 0.4,
        "max_tokens": 1200,
    }

    started = time.perf_counter()
    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=45)
    elapsed_ms = round((time.perf_counter() - started) * 1000)

    if response.status_code != 200:
        detail = response.text[:300]
        raise RuntimeError(f"Groq API error ({response.status_code}): {detail}")

    data = response.json()
    answer_text = data["choices"][0]["message"]["content"].strip()
    usage = data.get("usage", {})

    return {
        "question": cleaned_question,
        "answer": answer_text,
        "model": chosen_model,
        "style": style,
        "latency_ms": elapsed_ms,
        "total_tokens": usage.get("total_tokens", 0),
    }
