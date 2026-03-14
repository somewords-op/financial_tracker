from database import get_db
from flask_bcrypt import generate_password_hash, check_password_hash

def create_user(username, hashed_password):
    db = get_db()
    user = {
        "username": username,
        "password": hashed_password
    }
    db['users'].insert_one(user)

def find_user(username):
    db = get_db()
    user = db['users'].find_one({"username": username})
    print(f"find_user: Retrieved user: {user}")  
    return user

def verify_user_password(stored_password, provided_password):
    """
    Verifies if the provided password matches the stored hashed password.
    """
    is_match = check_password_hash(stored_password, provided_password)
    print(f"Verifying password: {provided_password} against hash: {stored_password}. Match: {is_match}")
    return is_match
