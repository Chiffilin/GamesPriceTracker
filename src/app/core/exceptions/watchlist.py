from app.core.exceptions.base import BusinessError


class WatchlistItemAlreadyExists(BusinessError):
    status_code = 409
    error_code = "WATCHLIST_ITEM_ALREADY_EXISTS"

    def __init__(self, game_id: int):
        super().__init__(f"Watchlist item already exists: id={game_id}")


class WatchlistItemNotFound(BusinessError):
    status_code = 404
    error_code = "WATCHLIST_ITEM_NOT_FOUND"

    def __init__(self, game_id: int):
        super().__init__(f"Watchlist item not found: id={game_id}")
