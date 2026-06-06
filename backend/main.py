from fastapi import FastAPI, Depends, HTTPException
from .models import MessageAnalysisRequest, CallAnalysisRequest, AnalysisResponse
from .services.ai_service import get_ai_provider, AIProvider
from .config import settings

app = FastAPI(title="AI Communication Firewall API")

@app.get("/")
async def root():
    return {"message": "AI Communication Firewall API is running", "provider": settings.AI_MODEL_PROVIDER}

@app.post("/analyze_message", response_model=AnalysisResponse)
async def analyze_message(
    request: MessageAnalysisRequest, 
    ai: AIProvider = Depends(get_ai_provider)
):
    try:
        context = {
            "sender": request.sender,
            "package_name": request.package_name,
            "timestamp": request.timestamp
        }
        result = await ai.analyze_message(request.content, context)
        return AnalysisResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze_call", response_model=AnalysisResponse)
async def analyze_call(
    request: CallAnalysisRequest, 
    ai: AIProvider = Depends(get_ai_provider)
):
    try:
        context = {
            "caller_name": request.caller_name,
            "caller_number": request.caller_number,
            "timestamp": request.timestamp
        }
        result = await ai.analyze_call(request.notes, context)
        return AnalysisResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
