from User import User

def test_user():
    obj = User("Ali", "Nasser")
    ans = obj.get_initials()# A. N
    assert ans == "A. N"
def test_user2():
    obj = User("ali", "Nasser")
    ans = obj.get_initials()# A. N
    assert ans == "A. N"