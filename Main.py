import budget as a
import expense as ex
from flask import Flask, render_template, redirect, url_for, request

main = a.budget(0, 0, 0)


app = Flask(__name__)

data = []

@app.route('/', methods=['GET', 'POST'])

def index():
    if request.method == 'POST':
        expense_type = request.form.get("etype")
        amount = request.form.get("amount")

        expense_id = str(hash((expense_type, amount)))
        
        new_expense = ex.expense(expense_id, expense_type, int(amount))
        data.append(new_expense)

        main.addbalance(int(amount))
        return redirect(url_for("index"))

    return render_template('index.html', data=data, Amount=main.getbalance())

@app.route('/table')

def table():
    return render_template('table.html', data=data)

@app.route('/deleteRow/<item_id>', methods=['POST'])

def deleteRow(item_id):

    if request.method == 'POST':
        for i in data:
            if i.getId() == item_id:
                data.remove(i)
                break   
    return redirect(url_for("table"))



if __name__ == '__main__':
    app.run(debug=True)



