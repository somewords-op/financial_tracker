from flask import Blueprint, request, jsonify
from models.notification_model import create_notification, get_notifications, mark_notification_as_read
from flask_jwt_extended import jwt_required, get_jwt_identity

notification_routes = Blueprint('notification', __name__)

# Create a new notification
@notification_routes.route('/notification', methods=['POST'])
@jwt_required()
def add_notification():
    user_id = get_jwt_identity()  
    data = request.get_json()
    message = data.get('message')
    create_notification(user_id, message)  
    return jsonify(message="Notification created successfully"), 201

# List all notifications for the authenticated user
@notification_routes.route('/notifications', methods=['GET'])
@jwt_required()
def list_notifications():
    user_id = get_jwt_identity()  
    notifications = get_notifications(user_id) 
    return jsonify(notifications=notifications), 200

# Mark a notification as read
@notification_routes.route('/notification/<notification_id>', methods=['PUT'])
@jwt_required()
def read_notification(notification_id):
    mark_notification_as_read(notification_id) 
    return jsonify(message="Notification marked as read"), 200
