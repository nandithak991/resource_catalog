from fastapi import FastAPI, Request
import secrets

from resource_catalog_service.routers.resources import router as resources_router

app = FastAPI()


@app.middleware("http")
async def add_request_id_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Request-Id"] = f"rcat-{secrets.token_hex(3)}"
    return response



@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(resources_router)