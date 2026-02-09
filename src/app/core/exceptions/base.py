class BusinessError(Exception):
    status_code: int = 400
    error_code: str = "BUSINESS_ERROR"
    detail: str = "Business error"

    def __init__(self, detail: str | None = None):
        if detail:
            self.detail = detail
        super().__init__(self.detail)
