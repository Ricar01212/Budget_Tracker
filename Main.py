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
            addUserIndb(username, password, 0)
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
        expense_type = request.form.get("etype")
        amount = request.form.get("amount")

        if not amount.isdigit():
            return redirect(url_for("home"))
        
        addExpenseIndb(expense_type, int(amount), session["user_id"])

        addBalance(session["user_id"], int(amount))
        return redirect(url_for("home"))
        
    return render_template('home.html', Amount=getUserBalance(session["user_id"]))

@app.route('/table')

def table():
    return render_template('table.html', data=getExpensesIndb(session["user_id"]))

@app.route('/deleteRow/<item_id>/<item_amount>', methods=['POST'])

def deleteRow(item_id, item_amount):
    if request.method == 'POST':
        removeExpenseIndb(item_id)
        removeBalance(session["user_id"], float(item_amount))

           
    return redirect(url_for("table"))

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



