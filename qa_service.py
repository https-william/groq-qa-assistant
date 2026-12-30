"""Multi-Provider LLM Client for the Question and Answer Workspace.

Supports Groq (default, with .env fallback), OpenAI, Google Gemini (OpenAI-compatible
endpoint), OpenRouter, and any Custom OpenAI-compatible API endpoint.
"""

from __future__ import annotations

import os
import time
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

PROVIDERS: dict[str, dict[str, Any]] = {
    "groq": {
        "label": "Groq",
        "base_url": "https://api.groq.com/openai/v1/chat/completions",
        "models": [
            "openai/gpt-oss-120b",
            "openai/gpt-oss-20b",
            "qwen/qwen3.8-27b",
        ],
    },
    "openai": {
        "label": "OpenAI",
        "base_url": "https://api.openai.com/v1/chat/completions",
        "models": [
            "gpt-4o-mini",
            "gpt-4o",
            "o3-mini",
        ],
    },
    "gemini": {
        "label": "Google Gemini",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        "models": [
            "gemini-2.5-flash",
            "gemini-2.5-pro",
        ],
    },
    "openrouter": {
        "label": "OpenRouter",
        "base_url": "https://openrouter.ai/api/v1/chat/completions",
        "models": [
            "openai/gpt-4o-mini",
            "anthropic/claude-3.5-sonnet",
            "meta-llama/llama-3.3-70b-instruct",
        ],
    },
    "custom": {
        "label": "Custom OpenAI-Compatible",
        "base_url": "",
        "models": [],
    },
}

AVAILABLE_MODELS = PROVIDERS["groq"]["models"]

STYLE_PROMPTS = {
    "balanced": (
        "You are a clear, accurate question-answering assistant. "
        "Answer the user's question directly in plain English with clean Markdown headings, "
        "lists, or tables when helpful."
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
    provider: str = "groq",
    custom_base_url: str | None = None,
) -> dict[str, Any]:
    """Send a question to Groq or any supported OpenAI-compatible LLM provider."""
    cleaned_question = question.strip()
    if not cleaned_question:
        raise ValueError("Question cannot be empty.")

    provider_id = provider.strip().lower() if provider else "groq"
    if provider_id not in PROVIDERS:
        provider_id = "groq"

    provider_cfg = PROVIDERS[provider_id]

    if provider_id == "custom":
        endpoint = (custom_base_url or "").strip()
        if not endpoint:
            raise ValueError("Enter a Custom Base URL (e.g. https://api.example.com/v1/chat/completions).")
        if not endpoint.endswith("/chat/completions"):
            endpoint = endpoint.rstrip("/") + "/chat/completions"
    else:
        endpoint = provider_cfg["base_url"]

    key = (api_key or "").strip()
    if not key and provider_id == "groq":
        key = os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            f"No API key provided for {provider_cfg['label']}. Click API Key in the top bar to paste one."
        )

    chosen_model = (model or "").strip()
    if not chosen_model:
        if provider_id == "groq":
            chosen_model = os.getenv("GROQ_MODEL", AVAILABLE_MODELS[0])
        elif provider_cfg["models"]:
            chosen_model = provider_cfg["models"][0]
        else:
            raise ValueError("Enter a model ID for your custom provider.")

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
    response = requests.post(endpoint, headers=headers, json=payload, timeout=45)
    elapsed_ms = round((time.perf_counter() - started) * 1000)

    if response.status_code != 200:
        detail = response.text[:300]
        raise RuntimeError(f"{provider_cfg['label']} API error ({response.status_code}): {detail}")

    data = response.json()
    answer_text = data["choices"][0]["message"]["content"].strip()
    usage = data.get("usage", {})

    return {
        "question": cleaned_question,
        "answer": answer_text,
        "provider": provider_id,
        "provider_label": provider_cfg["label"],
        "model": chosen_model,
        "style": style,
        "latency_ms": elapsed_ms,
        "total_tokens": usage.get("total_tokens", 0),
    }
