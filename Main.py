import budget as a
import expense as ex
from flask import Flask, render_template, redirect, url_for, request, session
from database import *


main = a.budget(0, 0, 0)


app = Flask(__name__)
app.secret_key = "Clave_Secreta" # For now this is going to be the secret key





@app.route('/', methods=['GET', 'POST'])

def register(): #register page
    error = None
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")
        if usernameExist(username):
            error = "This username already exist"
        else:
            addUserIndb(username, password)
            return redirect(url_for("login"))

    return render_template('register.html', methods = ['GET', 'POST'], error=error)

@app.route('/login', methods=['GET', 'POST'])

def login(): #login page
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")

        if (usernameExist(username) and checkPassword(username, password)):
            user = getUser(username)
            session["user_id"] = user.id
            return redirect(url_for("home"))
        else:
            return redirect(url_for("login"))
    
    return render_template('login.html', methods = ['GET', 'POST'])



@app.route('/home', methods=['GET', 'POST'])

def home():

    if request.method == 'POST':
        action = request.form.get("action")

        if action == "expense":
            expense_type = request.form.get("etype")
            amount = request.form.get("expenseAmount")

            if not amount:
                return redirect(url_for("home"))
            
            addExpenseIndb(expense_type, float(amount), session["user_id"])

            return redirect(url_for("home"))

        if action == "income":
            income_type = request.form.get("itype")
            amount = request.form.get("incomeAmount")
            
            if not amount:
                return redirect(url_for("home"))
                        
            addIncomeIndb(income_type, float(amount), session["user_id"])
            
            return redirect(url_for("home")) 
            
        
    return render_template('home.html', username=getUsername(session["user_id"]), Income=float(getIncomeAmount(session["user_id"])), Budget=float(getBudgetAmount(session["user_id"])), Balance=float(getBalance(session["user_id"])), Expense=float(getExpenseAmount(session["user_id"])), recent = getRecentExpenses(session["user_id"]))

@app.route('/history')

def history():
    return render_template('history.html', expenses=getExpensesIndb(session["user_id"]), incomes=getIncomeIndb(session["user_id"]))

@app.route('/deleteRow/<item_id>/<action>', methods=['POST'])

def deleteRow(item_id, action):
    if request.method == 'POST':
        if action == 'expense':
            removeExpenseIndb(item_id)
        if action == 'income':
            removeIncomeIndb(item_id)
    return redirect(url_for("history"))

@app.route('/analytics')

def analytics():
    return render_template('analytics.html')

@app.route('/more',methods=['GET', 'POST'])

def more():  #TODO Implement monthlyincome and budget
    if request.method == 'POST':
        monthlyIncome = request.form.get("monthlyIncome")
        budget = request.form.get("budget")
        
        return redirect(url_for("more"))
    
    return render_template('more.html')

if __name__ == '__main__':
    app.run(debug=True)



