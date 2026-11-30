# EduMentor AI

A small AI-powered study companion built with FastAPI, vanilla JavaScript, HTML/CSS and the OpenAI API. The UI streams answers and includes quick-start study prompts.

## Features
- Streaming assistant responses
- Topic explanation and study prompts
- Quiz and note-summary prompt shortcuts
- Responsive chat interface
- FastAPI health endpoint
- Docker container

## Run locally
1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install packages: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set your OpenAI API key.
5. Load environment variables (or export them in your shell).
6. Run: `uvicorn app.main:app --reload`
7. Open `http://127.0.0.1:8000`

### Windows PowerShell
Set environment variables in the terminal before running:
`$env:OPENAI_API_KEY="your-key"`
`$env:OPENAI_MODEL="gpt-4o-mini"`
`uvicorn app.main:app --reload`

## Docker
Build: `docker build -t edumentor-ai .`
Run: `docker run -p 8000:8000 -e OPENAI_API_KEY="your-key" edumentor-ai`

## Deployment
Deploy as a Docker web service on a platform that supports containers. Set `OPENAI_API_KEY` and (optionally) `OPENAI_MODEL` as environment variables. Do not commit secrets.

## Important
This is a starter project. Before presenting it as your work, run it, understand its components, customize it and document what you personally changed. It calls a hosted model API; it does not train a model from scratch.
