from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent

app = FastAPI(title="Vulnerable Company Bot")

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    return {"reply": run_agent(req.message)}