from TempConverter import TempConverter

def test_temp_converter():
    obj = TempConverter(5)
    f = obj.to_fahrenheit()
    assert f == 41

def test_temp_converter2():
    obj = TempConverter(10)
    f = obj.to_fahrenheit()
    assert f == 50