from flask import Blueprint, request, jsonify
from utils.helpers import generate_financial_statement
from database import get_db  # Make sure to import your DB connection

statement_routes = Blueprint('statement_routes', __name__)

@statement_routes.route('/financial-statements', methods=['GET'])
def get_financial_statement():
    user_id = request.args.get('user_id')
    statement_type = request.args.get('statement_type')

    # Check for missing required fields
    missing_fields = []
    if not user_id:
        missing_fields.append("user_id")
    if not statement_type:
        missing_fields.append("statement_type")

    if missing_fields:
        return jsonify({"error": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    try:
        # Log the user_id to check if it's being passed correctly
        print(f"Received user_id: {user_id} and statement_type: {statement_type}")

       
        db = get_db() 
        transactions = db.transactions.find({"user_id": user_id})  

        if not transactions:
            return jsonify({"error": f"No transactions found for user_id: {user_id}"}), 404
        
        
        statement = generate_financial_statement(user_id, statement_type)

        return jsonify(statement), 200

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": "An error occurred while processing your request."}), 500
