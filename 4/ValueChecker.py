class ValueChecker:
    def __init__(self, value, min_limit, max_limit):
        self.value = value
        self.min_limit = min_limit
        self.max_limit = max_limit

    def is_within_range(self):
        if self.value >= self.min_limit and self.value <= self.max_limit:
            return True
        else:
            return False