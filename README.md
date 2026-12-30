# Multi-Provider LLM Q&A Assistant

[![CI](https://github.com/https-william/groq-qa-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/https-william/groq-qa-assistant/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A fast, zero-framework web workspace for querying modern LLM APIs through a unified OpenAI-compatible FastAPI proxy. Supports **Groq**, **OpenAI**, **Google Gemini**, **OpenRouter**, and any custom OpenAI-compatible endpoint, with per-request model switching, client-side API key management, latency/token telemetry, and XSS-safe Markdown rendering.

## Architecture

```mermaid
flowchart LR
    A[Browser Q&A Workspace] -->|Question + Model + Optional BYOK Header| B[FastAPI Proxy /api/ask]
    B --> C[Unified Provider Router]
    C --> D1[Groq API]
    C --> D2[OpenAI API]
    C --> D3[Google Gemini API]
    C --> D4[OpenRouter / Custom Endpoint]
    D1 & D2 & D3 & D4 -->|Answer + Usage| B
    B -->|JSON + Latency ms + Token Count| A
```

## Features

- **Multi-provider routing:** Switch between Groq (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`), OpenAI, Google Gemini, OpenRouter, or a custom base URL without changing backend code.
- **Bring-Your-Own-Key (BYOK) + `.env` fallback:** Paste any provider key directly in the browser settings dialog (stored locally in `localStorage` and forwarded only per request) or configure a server-side default in `.env`.
- **Structured responses:** Renders headings, bold/italic text, ordered/unordered lists, tables, and fenced code blocks safely in the browser with one-click copy.
- **Answer modes:** Toggle between `balanced`, `concise`, and `study_tutor` system prompts, with live response latency (`ms`) and token usage telemetry on every turn.

## API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service status, available providers, and whether a server `.env` key is configured |
| `POST` | `/api/ask` | Accepts `{ question, model, style, provider, api_key?, base_url? }` and returns formatted answer + metrics |

## Quick Start

```bash
git clone https://github.com/https-william/groq-qa-assistant.git
cd groq-qa-assistant
pip install -r requirements.txt
cp .env.example .env
```

Add your `GROQ_API_KEY` to `.env` (or leave it blank and enter any provider key inside the browser UI), then start the server:

```bash
python app.py
```

Open `http://127.0.0.1:8002` in your browser.

## Run Tests

```bash
pytest -v
```

## Author & Context

Built by **Popoola William Ariseoluwa** (Financial Technology, Matric No: `24AG034864`) as part of applied AI systems coursework (`CSC 331`, Covenant University). Released under the [MIT License](LICENSE).
