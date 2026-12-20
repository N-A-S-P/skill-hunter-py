from fastapi import FastAPI
from .routers import lookups

app = FastAPI(
    title="Skill Hunter API",
    description="API for Skill Hunter application", version="1.0.0"
)

app.include_router(lookups.router)

@app.get("/health")
def health():
    return {"status": "healthy"}
