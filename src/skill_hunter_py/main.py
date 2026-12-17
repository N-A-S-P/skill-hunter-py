from fastapi import FastAPI

app = FastAPI(
    title="Skill Hunter API",
    description="API for Skill Hunter application", version="1.0.0"
)

@app.get("/health")
def health():
    return {"status": "healthy"}
