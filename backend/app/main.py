
from fastapi import FastAPI

app = FastAPI(
    title="FinMind AI API",
    description="AI-powered banking transaction investigation platform",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": "finmind-ai-backend",
        "version": "0.1.0",
    }
