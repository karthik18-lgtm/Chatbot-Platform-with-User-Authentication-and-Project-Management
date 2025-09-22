from fastapi import APIRouter, Depends
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    agent_id: int

@router.post("/")
async def chat(request: ChatRequest, token: str = Depends(oauth2_scheme)):
    # Return a mock fixed reply ignoring input message
    return {
        "reply": f"Mock reply to your message: '{request.message}'. (OpenAI API temporarily unavailable)"
    }
