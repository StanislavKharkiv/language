from fastapi import FastAPI
from pydantic import BaseModel
import requests, os

app = FastAPI()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")


class TranslateRequest(BaseModel):
    text: str
    target_lang: str = "English"
    model: str = "mistral"  # можно выбрать: mistral, llama2:13b, phi3 ...

@app.get("/")
def root():
    return {"message": "Python + Ollama is running"}

@app.post("/translate")
def translate(req: TranslateRequest):
    prompt = f"Translate this text into {req.target_lang}: {req.text}"

    response = requests.post(
        f"{OLLAMA_HOST}/api/generate",
        json={"model": req.model, "prompt": prompt},
        stream=True
    )

    result = ""
    for line in response.iter_lines():
        if line:
            chunk = line.decode("utf-8")
            if '"response":"' in chunk:
                part = chunk.split('"response":"')[1].split('"')[0]
                result += part

    return {
        "model": req.model,
        "target_lang": req.target_lang,
        "translation": result.strip()
    }

# from fastapi import FastAPI
# import requests, os

# app = FastAPI()

# OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# @app.get("/")
# def root():
#     return {"message": "Python + Ollama is running"}

# @app.get("/translate")
# def translate(text: str, target_lang: str = "English"):
#     prompt = f"Translate this text into {target_lang}: {text}"

#     response = requests.post(
#         f"{OLLAMA_HOST}/api/generate",
#         json={"model": "mistral", "prompt": prompt}
#     )

#     result = ""
#     for line in response.iter_lines():
#         if line:
#             chunk = line.decode("utf-8")
#             if '"response":"' in chunk:
#                 part = chunk.split('"response":"')[1].split('"')[0]
#                 result += part

#     return {"translation": result}