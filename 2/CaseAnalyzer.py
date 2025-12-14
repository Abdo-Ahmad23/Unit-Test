from curses.ascii import islower


class CaseAnalyzer:
    def __init__(self, text):
        self.text = text

    def is_all_uppercase(self):
        s = self.text
        for c in s:
            if islower(c):
                return False
        return True