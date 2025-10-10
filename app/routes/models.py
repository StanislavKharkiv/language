from fastapi import APIRouter
from config import MODELS

router = APIRouter()

@router.get("/models")
def get_models():
    return {"models": MODELS}
