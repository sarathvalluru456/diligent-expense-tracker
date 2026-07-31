from fastapi import FastAPI, HTTPException, Query
from collections import defaultdict

from src.models import ExpenseCreate, Expense
from src.storage import load_expenses, save_expenses

app = FastAPI(
    title="Smart Expense Tracker API",
    description="REST API for managing personal expenses.",
    version="1.0.0",
)


@app.post('/expenses', response_model=Expense)
def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()
    new_expense = Expense(**expense.model_dump())
    expenses.append(new_expense.model_dump(mode='json'))
    save_expenses(expenses)
    return new_expense


@app.get('/expenses')
def get_expenses(category: str | None = Query(default=None)):
    expenses = load_expenses()
    if category:
        expenses = [e for e in expenses if e['category'].lower() == category.lower()]
    return expenses


@app.get('/expenses/summary')
def get_summary(category: str | None = Query(default=None)):
    expenses = load_expenses()

    if category:
        total = sum(e['amount'] for e in expenses if e['category'].lower() == category.lower())
        return {'category': category, 'total': total}

    overall = sum(e['amount'] for e in expenses)

    by_category = defaultdict(float)
    for e in expenses:
        by_category[e['category']] += e['amount']

    return {'overall_total': overall, 'by_category': dict(by_category)}


@app.delete('/expenses/{expense_id}')
def delete_expense(expense_id: str):
    expenses = load_expenses()
    updated = [e for e in expenses if e['id'] != expense_id]

    if len(updated) == len(expenses):
        raise HTTPException(status_code=404, detail='Expense not found')

    save_expenses(updated)
    return {'message': 'Expense deleted successfully'}