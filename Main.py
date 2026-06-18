import budget as a
from flask import Flask, render_template, request

main = a.budget(0)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])

def index():
    if request.method == 'POST':
        expense_type = request.form.get("etype")
        quantity = request.form.get("quantity")
        
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)



