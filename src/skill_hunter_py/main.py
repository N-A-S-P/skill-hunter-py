from fastapi import FastAPI
from .routers import address, company, lookups

app = FastAPI(
    title="Skill Hunter API",
    description="API for Skill Hunter application", version="1.0.0"
)

app.include_router(address.router)
app.include_router(company.router)
app.include_router(lookups.router)

@app.get("/health")
def health():
    return {"status": "healthy"}
