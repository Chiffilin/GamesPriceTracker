"""API v1 router."""
from fastapi import APIRouter

from app.api.v1 import auth, game, price, telegram, watchlist

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["watchlist"])
api_router.include_router(game.router, prefix="/games", tags=["games"])
api_router.include_router(price.router, prefix="/prices", tags=["prices"])
api_router.include_router(telegram.router, prefix="/user", tags=["user"])
