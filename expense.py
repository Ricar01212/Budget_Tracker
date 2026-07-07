class expense:
    def __init__(self, id, expense_type, quantity):
        self.id = id
        self.expense_type = expense_type
        self.quantity = quantity

    def getEtype(self):
        return self.expense_type
    
    def getQuantity(self):
        return self.quantity
    
    def getId(self):
        return self.id
    
    