from InventoryItem import InventoryItem

def test_x():
    obj = InventoryItem("ayhaja", 100)
    ans = obj.is_low_stock(50)# Sufficient Stock
    assert ans == "Sufficient Stock"

def test_2():
    obj = InventoryItem("ayhaja", 100)
    ans = obj.is_low_stock(500)# Low Stock
    assert ans == "Low Stock"