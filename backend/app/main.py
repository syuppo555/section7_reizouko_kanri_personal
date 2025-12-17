from fastapi import FastAPI
from app.core.cors import setup_cors
from app.db import engine
from app.models.base import Base
from app.models import item  # noqa: F401（モデル読み込みのため）
from app.routers.items import router as items_router
from app.routers import auth as auth_router

app = FastAPI()
setup_cors(app)  # ← app生成直後、router include より前に呼ぶ

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth_router.router)
app.include_router(items_router)
