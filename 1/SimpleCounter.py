class SimpleCounter:
    def __init__(self, count):
        self.count = count
    def increment(self):
        self.count+=1
        return self.count
    def get_count(self):
        return self.count