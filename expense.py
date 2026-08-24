class expense:
    def __init__(self, id, expense_type, amount):
        self.id = id
        self.expense_type = expense_type
        self.amount = amount

    def getEtype(self):
        return self.expense_type
    
    def getAmount(self):
        return self.amount
    
    def getId(self):
        return self.id

    
    