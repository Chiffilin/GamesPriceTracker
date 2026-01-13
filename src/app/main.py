from fastapi import FastAPI

from app.api import price

app = FastAPI(title="GamesPriceTracker")

app.include_router(price.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
