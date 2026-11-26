# Enterprise Smart Inventory & Asset System

A Python 3 console application demonstrating Object-Oriented Programming.

## Features
- Abstract `LibraryItem` base class using `abc.ABC`
- `Book`, `Magazine`, and `DigitalMedia` subclasses
- Encapsulation with double-underscore attributes
- `@property` and setters for validated attributes
- Polymorphic `display_info()` methods
- Dunder methods: `__str__`, `__len__`, `__repr__`, `__eq__`
- Add, list, search, and remove inventory items
- JSON persistence in `inventory.json`

## Project structure

```text
smart_inventory_system/
├── main.py
├── library_item.py
├── inventory.py
└── README.md
```

## Requirements
Python 3.9 or newer. No third-party packages are required.

## Run

Open a terminal in this folder and run:

```bash
python main.py
```

The application creates `inventory.json` automatically when an item is saved.

## OOP concepts demonstrated
| Concept | Implementation |
|---|---|
| Abstraction | `LibraryItem(ABC)` and abstract methods |
| Inheritance | `Book`, `Magazine`, `DigitalMedia` |
| Encapsulation | Private attributes such as `__title` |
| Properties | Validated `title` and `year` setters |
| Polymorphism | Each subclass overrides `display_info()` |
| Dunder methods | `__str__`, `__len__`, `__repr__`, `__eq__` |
