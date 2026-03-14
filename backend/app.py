from flask import Flask
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS 
from config import Config
from database import init_db  
from routes.auth_routes import auth_routes
from routes.transaction_routes import transaction_routes
from routes.budget_routes import budget_routes
from routes.notification_routes import notification_routes
from routes.statement_routes import statement_routes


app = Flask(__name__)
app.config.from_object(Config)


CORS(app, origins=["http://localhost:8000", "http://127.0.0.1:8000"])  

# Initialize extensions
bcrypt = Bcrypt(app)  
jwt = JWTManager(app)  

# Initialize database
init_db(app)  

# Register blueprints for modular route handling
app.register_blueprint(auth_routes)  
app.register_blueprint(transaction_routes)  
app.register_blueprint(budget_routes)  
app.register_blueprint(notification_routes)  
app.register_blueprint(statement_routes)  

if __name__ == "__main__":
    app.run(debug=True)  