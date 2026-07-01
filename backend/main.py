from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ai_models
import memory

app = FastAPI(title="Therapist Brain Core Dashboard API", version="2.5")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmotionRequest(BaseModel):
    emotion: str

class AdviceResponse(BaseModel):
    emotion: str
    advice: str

@app.get("/")
def read_root():
    return {"status": "Online", "module": "v2_upgraded"}

@app.post("/api/get-advice", response_model=AdviceResponse)
def get_advice(request: EmotionRequest):
    emotion = request.emotion.lower()
    advice = ai_models.generate_advice(emotion)
    memory.log_interaction(emotion, advice)
    return {"emotion": emotion, "advice": advice}

@app.get("/api/history")
def fetch_logs():
    """Endpoint serving the analytics dashboard data."""
    return memory.get_history()