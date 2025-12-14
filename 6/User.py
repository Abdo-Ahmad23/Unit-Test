class User:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    def get_initials(self):
        self.first = self.first.title()# ali -> Ali
        self.last = self.last.title()
        c1 = self.first[0]
        c2 = self.last[0]
        return f"{c1}. {c2}"