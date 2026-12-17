class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_items = []

    def borrow(self, item):
        self.borrowed_items.append(item)

    def return_item(self, item):
        if item in self.borrowed_items:
            self.borrowed_items.remove(item)