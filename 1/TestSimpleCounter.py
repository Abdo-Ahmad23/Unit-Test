from SimpleCounter import SimpleCounter

def test_simple_counter():
    """
    coun1 = 0
    increment
    count2 = 1
    :return:
    """
    obj = SimpleCounter(0)
    count1 = obj.get_count()
    obj.increment()
    count2 = obj.get_count()
    assert count2 - count1 == 1
def test_simple_counter2():
    """
    coun1 = 0
    increment
    count2 = 1
    :return:
    """
    obj = SimpleCounter(0)##0
    count1 = obj.get_count()
    obj.increment()##1
    obj.increment()##2
    count2 = obj.get_count()
    assert count2 - count1 == 2
