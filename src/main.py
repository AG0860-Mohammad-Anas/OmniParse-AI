from fastapi import FastAPI
from src.api.routes.documents import router as documents_router
from src.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)
app.include_router(documents_router, prefix=settings.API_V1_STR)

@app.get("/health")
def health_check() -> dict[str,str]:
    return {"status": "ok"}