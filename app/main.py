from fastapi import FastAPI
from routes import translate, models

app = FastAPI(title="Ollama Translator")

@app.get("/")
def root():
    return {"message": "Python + Ollama is running"}

app.include_router(translate.router)
app.include_router(models.router)
