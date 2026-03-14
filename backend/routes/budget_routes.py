from flask import Blueprint, request, jsonify
from models.budget_model import create_budget, get_budgets, update_budget, delete_budget
from flask_jwt_extended import jwt_required, get_jwt_identity
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

budget_routes = Blueprint('budget', __name__)

@budget_routes.route('/budget', methods=['POST'])
@jwt_required()
def add_budget():
    try:
        user_id = get_jwt_identity()
        data = request.get_json()

        if not data:
            return jsonify({"message": "Request body must be JSON"}), 400

        amount = data.get('amount')
        category = data.get('category')
        
        if not amount or not category:
            return jsonify({"message": "Amount and category are required."}), 400

        create_budget(user_id, amount, category)
        return jsonify(message="Budget created successfully"), 201
    except Exception as e:
        print(f"Error during budget creation: {e}")
        return jsonify({"message": "An error occurred while creating the budget."}), 500

from bson import ObjectId

@budget_routes.route('/budgets', methods=['GET'])
@jwt_required()
def list_budgets():
    try:
        user_id = get_jwt_identity()
        logging.info(f"Fetching budgets for user_id: {user_id}")

        if not user_id:
            logging.error("JWT identity is missing.")
            return jsonify({"message": "User not authenticated."}), 401

        # Get the budgets for the user
        budgets = get_budgets(user_id) or []
        
        # Convert ObjectId to string before returning JSON
        budgets_serializable = []
        for budget in budgets:
            budget['_id'] = str(budget['_id'])  
            budgets_serializable.append(budget)

        return jsonify(budgets=budgets_serializable), 200
    except Exception as e:
        logging.error(f"Error retrieving budgets: {e}")
        return jsonify({"message": "An error occurred while retrieving budgets."}), 500


@budget_routes.route('/budget/<budget_id>', methods=['PUT'])
@jwt_required()
def edit_budget(budget_id):
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"message": "Request body must be JSON"}), 400
        
        # Validate amount field
        amount = data.get('amount')
        if amount is None:
            return jsonify({"message": "Amount is required to update the budget."}), 400
        
        update_budget(budget_id, amount)
        return jsonify(message="Budget updated successfully"), 200
    except Exception as e:
        print(f"Error updating budget: {e}")
        return jsonify({"message": "An error occurred while updating the budget."}), 500
    
    
@budget_routes.route('/budget/<budget_id>', methods=['DELETE'])
@jwt_required()
def remove_budget(budget_id):
    try:
        delete_budget(budget_id)
        return jsonify(message="Budget deleted successfully"), 200
    except Exception as e:
        print(f"Error deleting budget: {e}")
        return jsonify({"message": "An error occurred while deleting the budget."}), 500




