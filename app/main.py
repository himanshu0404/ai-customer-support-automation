from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from .agent import respond, capture_lead
from .store import init_db, list_leads

load_dotenv()
BASE = Path(__file__).resolve().parent
app = FastAPI(title="AI Customer Support Automation", version="1.0.0",
              description="Customer support, sales and lead-generation assistant.")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.on_event("startup")
def startup():
    init_db()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    history: list[dict[str, Any]] = []

class LeadRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=254)
    company: str = Field(default="", max_length=160)
    requirement: str = Field(default="", max_length=1000)

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/chat")
def chat(payload: ChatRequest):
    try:
        return {"reply": respond(payload.message, payload.history)}
    except Exception:
        raise HTTPException(status_code=502, detail="The assistant is temporarily unavailable.")

@app.post("/api/leads")
def create_lead(payload: LeadRequest):
    lead_id = capture_lead(payload.model_dump())
    return {"id": lead_id, "message": "Lead captured successfully."}

@app.get("/api/leads")
def get_leads():
    return {"leads": list_leads()}
