class budget:
    def __init__(self, balance, income, expenses):
        self.balance = balance
        self.income = income
        self.expenses = expenses
        
    def addbalance(self, balance):
        self.balance += balance

    def addincome(self, income):
        self.income += income

    def addexpenses(self, expense):
        self.expenses += expense

    def getbalance(self):
        return self.balance
    
    def getincome(self):
        return self.income
    
    def getexpenses(self):
        return self.expenses
    
    def removeBalance(self, balance):
        self.balance -= balance
    


