from fastapi import FastAPI

app = FastAPI(
    title="ML Model Registry API",
    description="A production-grade API for registering and serving ML models",
    version="0.1.0",
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}