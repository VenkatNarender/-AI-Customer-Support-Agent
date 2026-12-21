from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.ai_service import generate_response


app = FastAPI(
    title="AI Customer Support Agent",
    description="AI-powered customer support and business operations agent",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "AI Customer Support Agent API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = generate_response(request.message)

        return {
            "response": response
        }

    except Exception as error:
        print(f"AI service error: {error}")

        return {
            "response": (
                "I'm temporarily unable to process your request "
                "because the AI service is unavailable. "
                "Please try again later."
            )
        }