from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import translate, models

app = FastAPI(title="Ollama Translator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
)

@app.get("/")
def root():
    return {"message": "Python + Ollama is running"}

app.include_router(translate.router)
app.include_router(models.router)
