class Book:
    def __init__(self, title: str, author: str, copies: int):
        self.title = title
        self.author = author
        if copies < 0:
            raise ValueError("copies cannot be negative")
        self._copies = copies

    @property
    def available(self) -> int:
        return self._copies

    @classmethod
    def from_line(cls, line: str) -> "Book":
        parts = [part.strip() for part in line.split(";")]
        if len(parts) != 3:
            raise ValueError(f"Invalid book line format: {line!r}")
        title, author, copies_str = parts
        return cls(title, author, int(copies_str))

    def borrow(self) -> None:
        if self._copies <= 0:
            raise ValueError(f"No copies available for '{self.title}'")
        self._copies -= 1

    def return_book(self) -> None:
        self._copies += 1

    def describe(self) -> str:
        return f"{self.title} by {self.author} ({self.available} available)"