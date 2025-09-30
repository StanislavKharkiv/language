from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from enum import Enum
import httpx
import os
import json

app = FastAPI()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

class ModelName(str, Enum):
    mistral = "mistral"
    llama2_13b = "llama2:13b"
    neural_chat = "neural-chat"

class TranslateRequest(BaseModel):
    text: str
    target_lang: str
    model: ModelName


class TranslateResponse(BaseModel):
    model: str
    target_lang: str
    translation: str


@app.get("/")
def root():
    return {"message": "Python + Ollama is running"}


@app.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateRequest):
    prompt = f"Translate this text into {req.target_lang}: {req.text}"

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{OLLAMA_HOST}/api/generate",
                json={"model": req.model, "prompt": prompt},
                timeout=60.0
            )
            response.raise_for_status()
        except httpx.RequestError as e:
            raise HTTPException(status_code=500, detail=f"Ollama request failed: {e}")

    # Parse streaming-like JSON safely
    result = ""
    for line in response.text.splitlines():
        if not line.strip():
            continue
        try:
            data = json.loads(line)
            if "response" in data:
                result += data["response"]
        except json.JSONDecodeError:
            continue

    if not result:
        raise HTTPException(status_code=500, detail="No translation received from Ollama")

    return TranslateResponse(
        model=req.model,
        target_lang=req.target_lang,
        translation=result.strip()
    )
