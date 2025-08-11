from fastapi import FastAPI
from .config import settings
from .api import soa_filter, soa_controller

app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    debug=settings.API_DEBUG
)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(soa_filter.router, prefix="/api")
app.include_router(soa_controller.router)
