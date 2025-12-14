class InventoryItem:
    def __init__(self, name, q):
        self.name = name
        self.q = q

    def is_low_stock(self, order):
        if self.q <= order:
            return "Low Stock"
        else:
            return "Sufficient Stock"