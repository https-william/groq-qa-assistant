# groq-qa-assistant

[![CI](https://github.com/https-william/groq-qa-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/https-william/groq-qa-assistant/actions/workflows/ci.yml)

Small FastAPI and browser Q&A app for querying Groq, OpenAI, Google Gemini, OpenRouter, or any OpenAI-compatible endpoint.

## What it does

Type a question in the browser, pick a model and answer style (`balanced`, `concise`, or `study_tutor`), and get a Markdown-rendered reply with latency and token count.

You can set a default `GROQ_API_KEY` in `.env` on the server, or paste a key for another provider in the browser settings modal. Browser keys stay in `localStorage` and are only sent with your request.

Default Groq models configured: `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, and `qwen/qwen3.8-27b`.

## Endpoints

- `GET /api/health` returns available providers and whether a server `.env` key is loaded.
- `POST /api/ask` takes `{ question, model, style, provider, api_key?, base_url? }` and returns the answer, latency in ms, and token usage.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

Add your `GROQ_API_KEY` to `.env` (or leave it empty and add a key in the UI), then run:

```bash
python app.py
```

Open `http://127.0.0.1:8002` in a browser.

## Tests

```bash
python -m pytest -v
```

---

Popoola William Ariseoluwa (`24AG034864`) · Financial Technology · CSC 331 · [MIT License](LICENSE)
