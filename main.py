from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# This allows your website to talk to your server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatInput(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "MediMind Backend is Running"}

@app.post("/chat")
def ask_ai(data: ChatInput):
    # This is a simple response for now to test it
    return {"reply": f"MediMind received your message: {data.message}"}