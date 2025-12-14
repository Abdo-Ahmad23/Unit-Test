class TempConverter:
    def __init__(self, c):
        self.c = c

    def to_fahrenheit(self):
        f = self.c * (9/5.0) + 32
        return f