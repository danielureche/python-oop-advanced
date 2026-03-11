# 🐍 Advanced Object-Oriented Programming in Python

A Python exercise series covering advanced OOP concepts: **multiple inheritance**, **polymorphism**, and a **mini project** that combines both into a functional library management system.

---

## 📁 Project Structure

```
python_oop_advanced/
├── exercises/
│   ├── 01_multiple_inheritance/
│   │   └── main.py              # Multiple inheritance with Logger and Notifier
│   └── 02_polymorphism/
│       └── main.py              # Polymorphism with Animal subclasses
└── mini_project/
    ├── models/
    │   ├── base.py              # Abstract base class: Publication
    │   ├── book.py              # Book subclass
    │   └── magazine.py          # Magazine subclass
    ├── services/
    │   ├── library.py           # Library class (multiple inheritance)
    │   ├── logger.py            # Logger mixin
    │   └── notifier.py          # Notifier mixin
    └── main.py                  # Entry point
```

---

## 📚 Module Breakdown

### 01 — Multiple Inheritance (`exercises/01_multiple_inheritance/main.py`)

Demonstrates how a class can inherit behavior from **multiple parent classes** simultaneously.

| Class | Role |
|---|---|
| `Logger` | Provides `log(msg)` — prints a `[LOG]` message |
| `Notifier` | Provides `send_notification(msg)` — prints a notification |
| `System(Logger, Notifier)` | Inherits from both; uses both methods in `process()` |

```python
system = System()
system.process()
# [LOG] Processing data...
# Notification: Process completed
```

---

### 02 — Polymorphism (`exercises/02_polymorphism/main.py`)

Demonstrates **polymorphism**: different subclasses share the same interface but produce different behavior.

| Class | `speak()` output |
|---|---|
| `Animal` | Raises `NotImplementedError` (forces override) |
| `Dog` | `"Guau!"` |
| `Cat` | `"Miaau!"` |

```python
animals = [Dog(), Cat()]
for a in animals:
    print(a.speak())  # Each responds differently to the same call
```

> `Animal.speak()` acts as an abstract method — subclasses **must** implement it or the call will fail.

---

## 🏛️ Mini Project — Library Management System

A complete system that applies multiple inheritance, polymorphism, and special (dunder) methods.

---

### Models

#### `base.py` — `Publication`

The abstract base class for all publication types.

| Member | Type | Description |
|---|---|---|
| `title` | attribute | Publication title |
| `pages` | attribute | Number of pages |
| `__len__()` | dunder | Returns `pages` — enables `len(publication)` |
| `__str__()` | dunder | Returns a formatted string — enables `print(publication)` |

#### `book.py` — `Book(Publication)`

Extends `Publication` with an `author` field.

```python
Book("Advanced Python", 240, "Guido van Rossum")
# Book: Advanced Python - Guido van Rossum (240 pages)
```

#### `magazine.py` — `Magazine(Publication)`

Extends `Publication` with an edition `number` field.

```python
Magazine("Science Today", 45, 120)
# Magazine: Science Today (N° 120, 45 pages)
```

---

### Services

#### `logger.py` — `Logger`

A **mixin** class that adds logging capability to any class that inherits from it.

```python
self.log("Added: Book: Advanced Python")
# [LOG] Added: Book: Advanced Python
```

#### `notifier.py` — `Notifier`

A **mixin** class that adds notification capability.

```python
self.send_notification("New publication available: ...")
# Notification: New publication available: ...
```

#### `library.py` — `Library(Logger, Notifier)`

The core service class. Inherits from both `Logger` and `Notifier` to automatically log and notify on every operation.

| Member | Type | Description |
|---|---|---|
| `__publications` | private | Internal list of publications |
| `add(publication)` | method | Adds a publication, logs and notifies |
| `show_catalog()` | method | Prints all publications |
| `catalog` | `@property` | Returns an immutable `tuple` of publications |

---

### Entry Point (`main.py`)

```python
library = Library()

book1    = Book("Advanced Python", 240, "Guido van Rossum")
magazine1 = Magazine("Science Today", 45, 120)

library.add(book1)
library.add(magazine1)
library.show_catalog()

print(book1)          # __str__  → Book: Advanced Python - Guido van Rossum (240 pages)
print(len(magazine1)) # __len__  → 45
```

---

## 📚 Key Concepts Summary

| Concept | Description |
|---|---|
| **Multiple inheritance** | A class inherits from two or more parent classes: `class Library(Logger, Notifier)` |
| **Mixin** | A small, focused class designed to be combined with others via multiple inheritance |
| **Polymorphism** | Different classes share the same method name but implement different behavior |
| **`NotImplementedError`** | Used to enforce that subclasses override a method (manual abstract method) |
| **`__str__`** | Controls how an object is displayed with `print()` or `str()` |
| **`__len__`** | Controls the result of `len()` on an object |
| **`__class__.__name__`** | Returns the name of the class at runtime — used in `Publication.__str__` |
| **`@property`** | Exposes private data safely; `catalog` returns a `tuple` to prevent external mutation |
