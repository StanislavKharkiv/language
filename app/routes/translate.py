from fastapi import APIRouter
from schemas import TranslateRequest, TranslateResponse
from services.ollama import generate_translation

router = APIRouter()

@router.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateRequest):
    translation = await generate_translation(req.model, req.target_lang, req.text)
    return TranslateResponse(
        model=req.model,
        target_lang=req.target_lang,
        translation=translation
    )
