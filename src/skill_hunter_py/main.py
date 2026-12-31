from pathlib import Path

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from skill_hunter_py.routers import address, company, engagement, lookups
from skill_hunter_py.schemas.errors import FieldErrors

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

@app.exception_handler(RequestValidationError)
async def handle_validation_error(
    _: Request,
    ex: RequestValidationError
) -> JSONResponse:
    errs = FieldErrors()

    for error in ex.errors():
        field = ".".join(
            str(part) for part in error["loc"][1:]
        ) or "body"
        errs.add(field, error["msg"])

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": errs.to_dict()}
    )
    

@app.get("/docs", include_in_schema=False)
def swagger_docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
        swagger_favicon_url="/static/leopard-colored.svg",
    )


@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}


app.include_router(address.router)
app.include_router(company.router)
app.include_router(engagement.router)
app.include_router(lookups.router)
