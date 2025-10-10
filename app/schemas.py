from pydantic import BaseModel
from config import ModelName

class TranslateRequest(BaseModel):
    text: str
    target_lang: str
    model: ModelName

class TranslateResponse(BaseModel):
    model: str
    target_lang: str
    translation: str
