from database import get_db
from bson.objectid import ObjectId
from bson import ObjectId
import logging
from pymongo.errors import WriteError

def create_transaction(user_id, amount, description, transaction_type, category):
    db = get_db() 
    try:
        transaction = {
            "user_id": user_id,
            "amount": amount,
            "description": description,
            "transaction_type": transaction_type,
            "category": category 
        }
        db['transactions'].insert_one(transaction)  
        logging.info("Transaction inserted into the database successfully")
    except Exception as e:
        logging.error(f"Failed to insert transaction: {e}")  
        raise


def get_transactions(user_id):
    db = get_db()
    transactions = list(db['transactions'].find({"user_id": user_id}))

    # Convert ObjectId to string for JSON serialization
    for transaction in transactions:
        transaction['_id'] = str(transaction['_id'])  
    
    return transactions



def update_transaction(transaction_id, amount, description, category):
    db = get_db()
    
    try:
        # Update the transaction in the database
        result = db['transactions'].update_one(
            {"_id": ObjectId(transaction_id)},
            {"$set": {"amount": amount, "description": description, "category": category}}
        )
        
        # Check if the update was acknowledged
        if result.modified_count == 0:
            raise ValueError("No transaction found to update or no changes were made.")
    
    except WriteError as e:
        logging.error(f"WriteError during transaction update: {str(e)}")
        raise
    except Exception as e:
        # Handle other exceptions
        logging.error(f"Error updating transaction: {str(e)}")
        raise

    
  

def delete_transaction(transaction_id):
    db = get_db()
    db['transactions'].delete_one({"_id": ObjectId(transaction_id)})
