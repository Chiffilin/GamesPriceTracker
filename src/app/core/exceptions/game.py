from app.core.exceptions.base import BusinessError


class GameAlreadyExistsError(BusinessError):
    status_code = 409
    error_code = "GAME_ALREADY_EXISTS"
    detail = "Game already exists"

    def __init__(self, game_id: int):
        super().__init__(f"Game already exists: id={game_id}")


class GameNotFoundError(BusinessError):
    status_code = 404
    error_code = "GAME_NOT_FOUND"
    detail = "Game not found"

    def __init__(self, game_id: int):
        super().__init__(f"Game not found: id={game_id}")
