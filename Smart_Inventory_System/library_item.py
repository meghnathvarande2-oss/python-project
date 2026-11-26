"""Abstract base class and concrete library item types."""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Common interface for every item tracked by the inventory."""

    def __init__(self, item_id: str, title: str, year: int):
        item_id = str(item_id).strip()
        title = str(title).strip()

        if not item_id:
            raise ValueError("Item ID cannot be empty.")
        if not title:
            raise ValueError("Title cannot be empty.")
        if not isinstance(year, int) or year < 0:
            raise ValueError("Year must be a non-negative integer.")

        self.__item_id = item_id
        self.__title = title
        self.__year = year

    @property
    def item_id(self):
        return self.__item_id

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Title cannot be empty.")
        self.__title = value

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Year must be a non-negative integer.")
        self.__year = value

    @abstractmethod
    def display_info(self) -> str:
        """Return formatted details for this specific item type."""

    @abstractmethod
    def to_dict(self) -> dict:
        """Convert this item into JSON-compatible data."""

    def __len__(self):
        """Length means title length for the common item interface."""
        return len(self.__title)

    def __str__(self):
        return f"{self.__class__.__name__} [{self.__item_id}]: {self.__title}"

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"item_id={self.__item_id!r}, title={self.__title!r}, "
            f"year={self.__year!r})"
        )

    def __eq__(self, other):
        if not isinstance(other, LibraryItem):
            return NotImplemented
        return self.__item_id == other.__item_id

    def __hash__(self):
        return hash(self.__item_id)


class Book(LibraryItem):
    def __init__(self, item_id: str, title: str, year: int,
                 author: str, pages: int):
        super().__init__(item_id, title, year)
        author = str(author).strip()
        if not author:
            raise ValueError("Author cannot be empty.")
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Pages must be a positive integer.")
        self.__author = author
        self.__pages = pages

    @property
    def author(self):
        return self.__author

    @property
    def pages(self):
        return self.__pages

    def display_info(self):
        return (
            f"[BOOK] {self.title} ({self.year}) | ID: {self.item_id} | "
            f"Author: {self.__author} | Pages: {self.__pages}"
        )

    def to_dict(self):
        return {
            "type": "book", "item_id": self.item_id,
            "title": self.title, "year": self.year,
            "author": self.__author, "pages": self.__pages
        }


class Magazine(LibraryItem):
    def __init__(self, item_id: str, title: str, year: int,
                 issue_number: int, publisher: str):
        super().__init__(item_id, title, year)
        if not isinstance(issue_number, int) or issue_number <= 0:
            raise ValueError("Issue number must be a positive integer.")
        publisher = str(publisher).strip()
        if not publisher:
            raise ValueError("Publisher cannot be empty.")
        self.__issue_number = issue_number
        self.__publisher = publisher

    @property
    def issue_number(self):
        return self.__issue_number

    @property
    def publisher(self):
        return self.__publisher

    def display_info(self):
        return (
            f"[MAGAZINE] {self.title} ({self.year}) | ID: {self.item_id} | "
            f"Issue: {self.__issue_number} | Publisher: {self.__publisher}"
        )

    def to_dict(self):
        return {
            "type": "magazine", "item_id": self.item_id,
            "title": self.title, "year": self.year,
            "issue_number": self.__issue_number,
            "publisher": self.__publisher
        }


class DigitalMedia(LibraryItem):
    def __init__(self, item_id: str, title: str, year: int,
                 file_format: str, file_size_mb: float):
        super().__init__(item_id, title, year)
        file_format = str(file_format).strip().lower().lstrip(".")
        if not file_format:
            raise ValueError("File format cannot be empty.")
        if not isinstance(file_size_mb, (int, float)) or file_size_mb <= 0:
            raise ValueError("File size must be a positive number.")
        self.__file_format = file_format
        self.__file_size_mb = float(file_size_mb)

    @property
    def file_format(self):
        return self.__file_format

    @property
    def file_size_mb(self):
        return self.__file_size_mb

    def display_info(self):
        return (
            f"[DIGITAL] {self.title} ({self.year}) | ID: {self.item_id} | "
            f"Format: {self.__file_format.upper()} | "
            f"Size: {self.__file_size_mb:.2f} MB"
        )

    def to_dict(self):
        return {
            "type": "digital", "item_id": self.item_id,
            "title": self.title, "year": self.year,
            "file_format": self.__file_format,
            "file_size_mb": self.__file_size_mb
        }


def item_from_dict(data: dict) -> LibraryItem:
    """Re-create a concrete item from saved JSON data."""
    item_type = data.get("type")
    common = (data["item_id"], data["title"], int(data["year"]))

    if item_type == "book":
        return Book(*common, data["author"], int(data["pages"]))
    if item_type == "magazine":
        return Magazine(*common, int(data["issue_number"]), data["publisher"])
    if item_type == "digital":
        return DigitalMedia(*common, data["file_format"], float(data["file_size_mb"]))

    raise ValueError(f"Unknown item type in data: {item_type!r}")
