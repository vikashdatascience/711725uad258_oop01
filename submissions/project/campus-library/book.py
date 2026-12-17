from item import Item


class Book(Item):
    def __init__(self, title, author, pages=0):
        super().__init__(title, author)
        self.pages = pages

    @classmethod
    def from_line(cls, line):
        title, author, pages = line.split(";")
        return cls(title, author, int(pages))

    def describe(self):
        return f"{self.title} by {self.author} ({self.pages} available)"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.pages})"