from fastapi import FastAPI

from app.api import price
from app.core.db import init_db

app = FastAPI(title="GamesPriceTracker")

@app.on_event("startup")
def on_startup() -> None:
    init_db()

app.include_router(price.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
