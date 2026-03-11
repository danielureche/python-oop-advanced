from .base import Publication

class Book(Publication):
    def __init__(self, title, pages, author):
        super().__init__(title, pages)
        self.author = author

    def __str__(self):
        return f"Book: {self.title} - {self.author} ({self.pages} pages)"

    
