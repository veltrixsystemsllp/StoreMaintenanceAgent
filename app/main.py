from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.core.config import get_settings
from app.infrastructure.db.base import Base
from app.infrastructure.db.seed import seed_reference_data
from app.infrastructure.db.session import SessionLocal, engine
from app.presentation.api.router import api_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_settings()
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as session:
        seed_reference_data(session)
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(api_router)


@app.get("/", include_in_schema=False)
def ui():
    return FileResponse(Path(__file__).resolve().parent.parent / "index.html")
