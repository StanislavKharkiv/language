import httpx, json
from fastapi import HTTPException
from config import OLLAMA_HOST, OLLAMA_OPTIONS

async def generate_translation(model: str, target_lang: str, text: str) -> str:
    prompt = f"Translate this text into {target_lang}: {text}"

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{OLLAMA_HOST}/api/generate",
                json={"model": model, "prompt": prompt, "options": OLLAMA_OPTIONS},
                timeout=60.0
            )
            response.raise_for_status()
        except httpx.RequestError as e:
            raise HTTPException(status_code=500, detail=f"Ollama request failed: {e}")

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

    return result.strip()
