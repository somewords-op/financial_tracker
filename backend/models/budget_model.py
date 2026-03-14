from database import get_db
from bson.objectid import ObjectId




def create_budget(user_id, amount, category):
    db = get_db()
    budget = {
        "user_id": user_id,
        "amount": amount,
        "category": category
    }
    db['budgets'].insert_one(budget)

def get_budgets(user_id):
    db = get_db()
    return list(db['budgets'].find({"user_id": user_id}))

def update_budget(budget_id, amount):
    db = get_db()
    db['budgets'].update_one({"_id": ObjectId(budget_id)}, {"$set": {"amount": amount}})
    
def delete_budget(budget_id):
    db = get_db()
    db['budgets'].delete_one({"_id": ObjectId(budget_id)})

