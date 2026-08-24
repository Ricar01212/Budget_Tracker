from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

engine = create_engine("sqlite:///expenses.db")

Base = declarative_base()

class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(100), nullable=False)
    expense_balance = Column(Integer)

    expenses = relationship("Expense", back_populates="user")
    #TODO income = relationship...

def addUserIndb(username, password, expense_balance):
        session = Session()

        newUser = User(username=username, password=password, expense_balance=expense_balance)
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

def getUserBalance(id):
    session = Session()

    user = session.query(User).filter_by(id=id).first()
    session.close()
    return user.expense_balance

def addBalance(id, expense_balance):
    session = Session()

    user = session.query(User).filter_by(id=id).first()
    user.expense_balance += expense_balance

    session.commit()
    session.close()

def removeBalance(id, expense_balance):
    session = Session()

    user = session.query(User).filter_by(id=id).first()
    user.expense_balance -= expense_balance
    
    session.commit()
    session.close()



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


class Income(Base):
    __tablename__ = "income"

    id = Column(Integer, primary_key=True)
    amount = Column(Float, nullable=False)
    frequency = Column(String(100))


class Budget(Base):
    __tablename__ = "budget"
    
    id = Column(Integer, primary_key=True)
    amount = Column(Integer, nullable=False)



Base.metadata.create_all(engine)    
Session = sessionmaker(bind=engine)