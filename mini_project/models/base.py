class Publication:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __len__(self):
        return self.pages

    def __str__(self):
        return f"{self.__class__.__name__}: {self.title} ({self.pages} pages)"
    
