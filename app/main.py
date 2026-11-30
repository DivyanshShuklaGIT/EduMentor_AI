import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="EduMentor AI")

client = (
    OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    if os.getenv("GEMINI_API_KEY")
    else None
)


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat")
async def chat(payload: ChatRequest):

    if not client:
        async def missing_key():
            yield "Please configure GEMINI_API_KEY in the environment."

        return StreamingResponse(
            missing_key(),
            media_type="text/plain"
        )

    async def stream_reply():
        try:
            stream = client.chat.completions.create(
                model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are EduMentor AI, a helpful study mentor. "
                            "Explain concepts clearly, encourage learning, "
                            "and use examples. Teach the reasoning."
                        ),
                    },
                    {
                        "role": "user",
                        "content": payload.message,
                    },
                ],
                stream=True,
            )

            for chunk in stream:
                content = chunk.choices[0].delta.content

                if content:
                    yield content

        except Exception as exc:
            yield f"\n[Request failed: {str(exc)}]"

    return StreamingResponse(
        stream_reply(),
        media_type="text/plain; charset=utf-8"
    )


app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "static" / "index.html")