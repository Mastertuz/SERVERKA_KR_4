class CustomExceptionA(Exception):
    def __init__(self, message: str = "Условие для CustomExceptionA не выполнено") -> None:
        self.status_code = 418
        self.error_code = "CUSTOM_A"
        self.message = message
        super().__init__(message)


class CustomExceptionB(Exception):
    def __init__(self, message: str = "Запрошенный ресурс не найден") -> None:
        self.status_code = 404
        self.error_code = "CUSTOM_B"
        self.message = message
        super().__init__(message)

