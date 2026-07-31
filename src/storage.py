import json
from pathlib import Path

FILE_PATH = Path('expenses.json')


def load_expenses():
    if not FILE_PATH.exists():
        return []
    with open(FILE_PATH, 'r') as f:
        return json.load(f)


def save_expenses(expenses):
    with open(FILE_PATH, 'w') as f:
        json.dump(expenses, f, indent=2)