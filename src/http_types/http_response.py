class HttpResponse:
    def __init__(self, body: dict = None, status_code: int = None) -> None:
        self.body = body or {}
        self.status_code = status_code or 200
