from fastapi import FastAPI
from app.db import engine
from app.models.base import Base
from app.models import item  # noqa: F401（モデル読み込みのため）
from app.routers.items import router as items_router

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    # 開発向け：起動時にテーブルを自動作成
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(items_router)

