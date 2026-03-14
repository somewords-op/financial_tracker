from flask import Blueprint, request, jsonify
from models.transaction_model import create_transaction, get_transactions, update_transaction, delete_transaction
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import get_db
from utils.helpers import check_budget  # Import the check_budget function
import logging


transaction_routes = Blueprint('transaction', __name__)



@transaction_routes.route('/transaction', methods=['POST'])
@jwt_required()
def add_transaction():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    amount = data.get('amount')
    description = data.get('description')
    transaction_type = data.get('transaction_type')
    category = data.get('category')
    
    # Create the transaction
    create_transaction(user_id, amount, description, transaction_type, category)
    
    
    check_budget(user_id, category, amount)  
    
    return jsonify(message="Transaction created successfully"), 201





@transaction_routes.route('/transactions', methods=['GET'])
@jwt_required()
def list_transactions():
    user_id = get_jwt_identity()
    try:
        transactions = get_transactions(user_id)
        return jsonify(transactions=transactions), 200
    except Exception as e:
        return jsonify(message=str(e)), 500 


@transaction_routes.route('/transaction/<transaction_id>', methods=['PUT'])
@jwt_required()
def edit_transaction(transaction_id):
    data = request.get_json()
    amount = data.get('amount')
    description = data.get('description')
    category = data.get('category')

    try:
        # Update the transaction
        update_transaction(transaction_id, amount, description, category)

        # Get the user ID for budget check
        user_id = get_jwt_identity()
        check_budget(user_id, category, amount)

        return jsonify(message="Transaction updated successfully"), 200
    except Exception as e:
        return jsonify(msg=str(e)), 500  



@transaction_routes.route('/transaction/<transaction_id>', methods=['DELETE'])
@jwt_required()
def remove_transaction(transaction_id):
    delete_transaction(transaction_id)
    return jsonify(message="Transaction deleted successfully"), 200

def check_and_notify_budget_exceed(user_id, category, amount):
    db = get_db()
    
    # Get the budget for the specified category and user
    budget = db['budgets'].find_one({"user_id": user_id, "category": category})
    
    if budget:
        
        total_spent = sum([t['amount'] for t in db['transactions'].find({"user_id": user_id, "category": category})])
        
        
        if total_spent + amount > budget['amount']:
           
            notification = {
                "user_id": user_id,
                "message": f"Alert: You've exceeded your budget for {category}.",
                "category": category
            }
            db['notifications'].insert_one(notification)
