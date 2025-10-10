import os
import sys
from enum import Enum

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

OLLAMA_OPTIONS = {
    "num_predict": 200,
    "num_ctx": 2048,
    "num_thread": 8,
}

models_env = os.getenv("MODELS", "").strip()
if not models_env:
    print("❌ ERROR: MODELS environment variable is not set in .env")
    sys.exit(1)

MODELS = [m.strip() for m in models_env.split() if m.strip()]

def make_model_enum(models: list[str]) -> Enum:
    return Enum(
        "ModelName",
        {m.replace(":", "_").replace("-", "_"): m for m in models},
        type=str
    )

ModelName = make_model_enum(MODELS)
