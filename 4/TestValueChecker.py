from ValueChecker import ValueChecker

def test_value_checker():
    obj = ValueChecker(5, 1, 9)
    ans = obj.is_within_range()##True
    assert ans == True
def test_value_checker2():
    obj = ValueChecker(100, 1, 9)
    ans = obj.is_within_range()##True
    assert ans == False
