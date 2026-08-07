from fastapi import FastAPI

app = FastAPI(
    title="OfficialApply API",
    description="Backend service for identifying and verifying official job application links.",
    version="1.0.0",
)


@app.get("/")
async def root():
    """
    Health check endpoint.
    """
    return {"message": "OfficialApply API is running"}