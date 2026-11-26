"""Inventory management and JSON persistence."""

import json
from pathlib import Path

from library_item import LibraryItem, item_from_dict


class Inventory:
    def __init__(self, storage_file="inventory.json"):
        self.__items = {}
        self.__storage_file = Path(storage_file)

    def add_item(self, item: LibraryItem):
        if not isinstance(item, LibraryItem):
            raise TypeError("Only LibraryItem objects can be added.")
        if item.item_id in self.__items:
            raise ValueError(f"An item with ID {item.item_id!r} already exists.")
        self.__items[item.item_id] = item

    def remove_item(self, item_id: str):
        item_id = str(item_id).strip()
        if item_id not in self.__items:
            raise KeyError(f"No item found with ID {item_id!r}.")
        return self.__items.pop(item_id)

    def get_item(self, item_id: str):
        return self.__items.get(str(item_id).strip())

    def list_items(self):
        return list(self.__items.values())

    def search_by_title(self, keyword: str):
        keyword = str(keyword).strip().casefold()
        if not keyword:
            return []
        return [
            item for item in self.__items.values()
            if keyword in item.title.casefold()
        ]

    def __len__(self):
        return len(self.__items)

    def save(self):
        """Save inventory safely using a temporary file then replace."""
        self.__storage_file.parent.mkdir(parents=True, exist_ok=True)
        temporary_file = self.__storage_file.with_suffix(
            self.__storage_file.suffix + ".tmp"
        )
        data = [item.to_dict() for item in self.__items.values()]

        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        temporary_file.replace(self.__storage_file)

    def load(self):
        if not self.__storage_file.exists():
            return

        with self.__storage_file.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Inventory file must contain a JSON list.")

        loaded_items = {}
        for record in data:
            item = item_from_dict(record)
            if item.item_id in loaded_items:
                raise ValueError(f"Duplicate item ID in file: {item.item_id}")
            loaded_items[item.item_id] = item

        self.__items = loaded_items
