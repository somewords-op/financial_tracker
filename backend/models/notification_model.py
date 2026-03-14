from database import get_db
from bson import ObjectId



# Function to create a notification
def create_notification(user_id, message):
    db = get_db()
    notification = {
        "user_id": user_id,
        "message": message,
        "read": False  
    }
    db['notifications'].insert_one(notification)

# Function to get all unread notifications for a user
def get_notifications(user_id):
    db = get_db()
    notifications = db['notifications'].find({"user_id": user_id, "read": False})

    # Convert ObjectId to string for JSON serialization
    notifications_list = []
    for notification in notifications:
        notification['_id'] = str(notification['_id'])  
        notifications_list.append(notification)

    return notifications_list


# Function to mark a notification as read
def mark_notification_as_read(notification_id):
    db = get_db()
    db['notifications'].update_one({"_id": ObjectId(notification_id)}, {"$set": {"read": True}})


# Function to update a notification (optional for additional features)
def update_notification(notification_id, updates):
    db = get_db()
    result = db['notifications'].update_one({"_id": notification_id}, {"$set": updates})
    return result.matched_count > 0 
