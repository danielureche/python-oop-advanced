from .base import Publication

class Magazine(Publication):
    def __init__(self, title, pages, number):
        super().__init__(title, pages)
        self.number = number

    def __str__(self):
        return f"Magazine: {self.title} (N° {self.number}, {self.pages} pages)"

