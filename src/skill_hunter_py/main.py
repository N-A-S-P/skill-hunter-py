from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.staticfiles import StaticFiles

from pathlib import Path

from .routers import address, company, lookups

app = FastAPI(
    title="Skill Hunter API",
    description="API for Skill Hunter application",
    version="1.0.0",
    docs_url=None,
)

app.mount(
    "/static",
    StaticFiles(directory=Path(__file__).parent / "static"),
    name="static"
)

app.include_router(address.router)
app.include_router(company.router)
app.include_router(lookups.router)


@app.get("/docs", include_in_schema=False)
def swagger_docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
        swagger_favicon_url="/static/leopard-colored.svg",
    )
@app.get("/health")
def health():
    return {"status": "healthy"}
