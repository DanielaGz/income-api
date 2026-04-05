class NotFoundException(Exception):
    def __init__(self, message: str = "Resource not found"):
        self.message = message
        super().__init__(self.message)

class DatabaseError(Exception):
    def __init__(self, message: str = "Database error occurred"):
        self.message = message
        super().__init__(self.message)
