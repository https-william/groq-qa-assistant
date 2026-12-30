# Groq Question & Answer System

**Student:** Popoola William Ariseoluwa  
**Course:** Financial Technology (CSC 331 — Artificial Intelligence)  
**Matric Number:** `24AG034864`

A lightweight web application built for **CSC 331 (Artificial Intelligence)** that lets users type any question on the frontend, sends it to the **Groq LLM API** (or OpenAI, Gemini, OpenRouter, or a custom endpoint via the browser API key sheet), and displays the formatted answer along with latency and token usage.

## Features

- Clean single-page frontend with model selection (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, and `qwen/qwen3.8-27b`) and answer styles (`balanced`, `concise`, `study_tutor`).
- FastAPI backend keeping the API key server-side in `.env` instead of exposing it in browser JavaScript.
- Session question history and one-click answer copy.
- Automated pytest suite.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create your local `.env` file from the template and paste your Groq API key:

```bash
cp .env.example .env
```

3. Start the server:

```bash
python app.py
```

4. Open `http://127.0.0.1:8002` in your browser and ask any question.

## Run tests

```bash
pytest -v
```
