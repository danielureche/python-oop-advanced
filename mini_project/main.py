from models.book import Book
from models.magazine import Magazine
from services.library import Library

# Create library
library = Library()

# Create posts
book1 = Book("Advanced Python", 240, "Guido van Rossum")
magazine1 = Magazine("Science today", 45, 120)

# Add to library
library.add(book1)
library.add(magazine1)

# Show catalog
library.show_catalog()

# Using special methods
print("\nSpecial methods:")
print(book1)            # __str__
print(len(magazine1))   # __len__

