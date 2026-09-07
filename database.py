from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import func

engine = create_engine("sqlite:///expenses.db")

Base = declarative_base()

class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(100), nullable=False)

    expenses = relationship("Expense", back_populates="user")
    income = relationship("Income", back_populates="user")
    budget = relationship("Budget", back_populates="user")

def addUserIndb(username, password):
        session = Session()

        newUser = User(username=username, password=password)
        session.add(newUser)
        session.commit()

        session.close()

def usernameExist(username):
    session = Session()

    exist = session.query(User).filter_by(username=username).first()

    if exist:
        session.close()
        return True
    
    session.close()
    return False

def checkPassword(username, password):
    session = Session()

    user = session.query(User).filter_by(username=username).first()

    if user == None:
        session.close()
        return False
    
    session.close()
    return user.password == password

def getUser(username):
    session = Session()

    user = session.query(User).filter_by(username=username).first()
    session.close()
    return user


def getUsername(id):
    session = Session()

    user = session.query(User).filter_by(id=id).first()

    session.close()
    return user.username





class Expense(Base):
    __tablename__ = "expense"

    id = Column(Integer, primary_key=True)
    type = Column(String(100), nullable=False)
    amount = Column(Float, nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)

    user = relationship("User", back_populates="expenses")

    def __repr__(self):
        return f"Expense(id: {self.id}, type: {self.type}, amount: {self.amount})"
    

def addExpenseIndb(type, amount, user_id):
    session = Session()

    new_expense = Expense(type=type, amount=amount, user_id=user_id)
    session.add(new_expense)
    session.commit()
    
    session.close()

def getExpensesIndb(user_id):
    session = Session()

    expenses = session.query(Expense).filter_by(user_id=user_id).all()
    session.close()

    return expenses

def removeExpenseIndb(id):
    session = Session()

    expense = session.query(Expense).filter_by(id=id).first()

    if expense:
        session.delete(expense)
        session.commit()

    session.close()

def getExpenseAmount(user_id):
    session = Session()

    amount = session.query(func.sum(Expense.amount)).filter_by(user_id=user_id).scalar()
    session.close()
    if not amount:
        return 0.0

    return amount

def getRecentExpenses(user_id):
    session = Session()

    expenses = session.query(Expense).filter_by(user_id=user_id).order_by(Expense.id.desc()).limit(10).all()

    session.close()
    return expenses


class Income(Base):
    __tablename__ = "income"

    id = Column(Integer, primary_key=True)
    amount = Column(Float, nullable=False)
    type = Column(String(100), nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)

    user = relationship("User", back_populates="income")


def getIncomeAmount(user_id):
    session = Session()

    totalIncome = session.query(func.sum(Income.amount)).filter_by(user_id=user_id).scalar()
    session.close()
    if (not totalIncome):
        return 0.0
    
    return totalIncome

def addIncomeIndb(type, amount, user_id):
    session = Session()

    newIncome = Income(amount=amount, type=type, user_id=user_id)
    session.add(newIncome)
    session.commit()
    session.close()

def getIncomeIndb(user_id):
    session = Session()

    incomes = session.query(Income).filter_by(user_id=user_id).all()
    session.close()
    return incomes

def removeIncomeIndb(id):
    session = Session()

    income = session.query(Income).filter_by(id=id).first()
    if income: 
        session.delete(income)
        session.commit()
    session.close()



class Budget(Base):
    __tablename__ = "budget"
    
    id = Column(Integer, primary_key=True)
    amount = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    
    user = relationship("User", back_populates="budget")

def getBudgetAmount(user_id):
    session = Session()

    Amount = session.query(func.sum(Budget.amount)).filter_by(user_id=user_id).scalar()
    session.close()
    if (not Amount):
        return 0.0
    return Amount

def getBalance(user_id):
    session = Session()

    expense = session.query(func.sum(Expense.amount)).filter_by(user_id=user_id).scalar()
    income = session.query(func.sum(Income.amount)).filter_by(user_id=user_id).scalar()
    session.close()
    if (not expense):
        expense = 0
    if (not income):
        income = 0

    return (income - expense)

     
Base.metadata.create_all(engine)    
Session = sessionmaker(bind=engine)