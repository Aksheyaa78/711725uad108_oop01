class Member:
    def __init__(self, name: str, max_books: int = 3):
        self.name = name
        self.max_books = max_books  # Uses the property setter for validation
        self._books: list = []

    @property
    def max_books(self) -> int:
        return self._max_books

    @max_books.setter
    def max_books(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool) or not (1 <= value <= 10):
            raise ValueError("max_books must be an integer from 1 to 10")
        self._max_books = value

    @property
    def books(self) -> tuple:
        return tuple(self._books)

    def can_borrow(self) -> bool:
        return len(self._books) < self.max_books