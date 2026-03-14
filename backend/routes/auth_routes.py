from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required
from models.user_model import create_user, find_user, verify_user_password
from flask_bcrypt import generate_password_hash

auth_routes = Blueprint('auth', __name__)

@auth_routes.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({"message": "Username and password are required."}), 400

        # Check if user already exists
        existing_user = find_user(username)
        if existing_user:
            return jsonify({"message": "User already exists."}), 409

        # Create user with hashed password
        hashed_password = generate_password_hash(password).decode('utf-8')  
        create_user(username, hashed_password)

        print(f"User registered with hashed password: {hashed_password}")  

        return jsonify({"message": "User registered successfully"}), 201
    except Exception as e:
        print(f"Error during registration: {str(e)}")  
        return jsonify({"message": "An error occurred during registration."}), 500

@auth_routes.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        user = find_user(username)
        print(f"Retrieved user for {username}: {user}")  

        # Check if user exists and verify the hashed password
        if user and verify_user_password(user['password'], password):
            access_token = create_access_token(identity=user['username'])
            return jsonify(access_token=access_token, user_id=str(user['_id'])), 200  
        else:
            print(f"Invalid credentials for user {username}.")  
            return jsonify({"message": "Invalid credentials"}), 401
    except Exception as e:
        print(f"Error during login: {str(e)}")  
        return jsonify({"message": "An error occurred during login."}), 500

@auth_routes.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    return jsonify(message="You have access to this endpoint"), 200
