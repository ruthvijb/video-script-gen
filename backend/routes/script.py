from fastapi import APIRouter
from pydantic import BaseModel
from backend.services.generator import generate_script


router= APIRouter()

class ScriptRequest(BaseModel):
    topic: str
    length: str= "medium"
    tone: str= "casual"

class ScriptResponse(BaseModel):
    script: str

@router.post("/generate-script", response_model= ScriptResponse)
def generate_script_endpoint(request: ScriptRequest):
    script= generate_script(request.topic, request.length, request.tone)
    return{
        "script": script
    }

