from models.transaction_model import get_transactions
from models.notification_model import create_notification
from models.budget_model import get_budgets
import logging

def check_budget(user_id, category, amount):
    budgets = get_budgets(user_id)
    total_spent = 0  

    # Ensure amount is a float for comparison
    try:
        amount = float(amount)  
    except ValueError:
        logging.error(f"Invalid amount value: {amount}")
        return  
    
    for budget in budgets:
        
        try:
            budget_amount = float(budget['amount'])  
        except ValueError:
            logging.error(f"Invalid budget amount value: {budget['amount']}")
            continue  
        
        # Debugging print statements
        logging.info(f"Comparing transaction amount: {amount} with budget amount: {budget_amount} for category: {category}")
        
        if budget['category'] == category:
           
            transactions = get_transactions(user_id)
            for tx in transactions:
                if tx['category'] == category:
                    total_spent += tx['amount']  
            
            total_spent += amount  

            # Check if the total spending exceeds the budget
            if total_spent > budget_amount:
                message = f"Warning: You have exceeded the budget for {category}."
                create_notification(user_id, message)
                break  # Exit once the budget is exceeded




def generate_balance_sheet(user_id):
    transactions = get_transactions(user_id)
    assets, liabilities, equity = 0, 0, 0

    # Classify transactions for balance sheet calculation
    for tx in transactions:
        tx_type = tx['transaction_type'].lower()  # Convert to lowercase for case-insensitive matching
        
        # Ensure the amount is a float (convert if it's a string)
        amount = float(tx['amount']) if isinstance(tx['amount'], str) else tx['amount']

        if tx_type == "investment":
            assets += amount
        elif tx_type == "expense":
            liabilities += amount
        elif tx_type == "income":
            equity += amount

    # Balance sheet structure
    balance_sheet = {
        "Assets": assets,
        "Liabilities": liabilities,
        "Equity": equity,
        "Balance": assets - liabilities
    }
    
    return balance_sheet


def generate_cash_flow(user_id):
    transactions = get_transactions(user_id)
    inflow, outflow = 0, 0

    # Calculate inflows and outflows
    for tx in transactions:
        tx_type = tx['transaction_type'].lower()  # Case-insensitive matching
        
        # Ensure the amount is a float (convert if it's a string)
        amount = float(tx['amount']) if isinstance(tx['amount'], str) else tx['amount']

        if tx_type in ["income", "investment"]:
            inflow += amount
        elif tx_type == "expense":
            outflow += amount

    # Cash flow structure
    cash_flow = {
        "Cash Inflow": inflow,
        "Cash Outflow": outflow,
        "Net Cash Flow": inflow - outflow
    }

    return cash_flow


def generate_transaction_record(user_id):
    transactions = get_transactions(user_id)
    filtered_transactions = []

    # Collect all transactions (no date filtering)
    for tx in transactions:
        # Ensure the amount is a float (convert if it's a string)
        amount = float(tx['amount']) if isinstance(tx['amount'], str) else tx['amount']

        filtered_transactions.append({
            "Category": tx['category'],
            "Amount": amount,
            "Description": tx['description'],
            "Type": tx['transaction_type'].capitalize()  # Ensure consistent display with capitalization
        })

    # Transactional record structure
    transaction_record = {
        "Transactions": filtered_transactions,
        "Total Transactions": len(filtered_transactions)
    }

    return transaction_record


def generate_financial_statement(user_id, statement_type):
    if statement_type == "balance_sheet":
        return generate_balance_sheet(user_id)
    elif statement_type == "cash_flow":
        return generate_cash_flow(user_id)
    elif statement_type == "transaction_record":
        return generate_transaction_record(user_id)
    else:
        raise ValueError("Invalid statement type. Choose 'balance_sheet', 'cash_flow', or 'transaction_record'.")

