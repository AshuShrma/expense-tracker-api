from flask import Flask, request, jsonify
from models import db, Expense

# 1. Define 'app' first
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'
db.init_app(app)

@app.route('/')
def home():
    return "<h1>Expense Tracker API is Active. Visit /expenses to see data.</h1>"

# 2. Add your routes AFTER 'app' is defined
@app.route('/expenses', methods=['GET'])
def get_expenses():
    all_expenses = Expense.query.all()
    output = []
    for e in all_expenses:
        output.append({"title": e.title, "amount": e.amount, "category": e.category})
    return jsonify(output)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)