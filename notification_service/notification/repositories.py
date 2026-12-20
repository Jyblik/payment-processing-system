from bson import ObjectId

from .mongo import notification_collection

def create_notification(data):
    result = notification_collection.insert_one(data)

    return notification_collection.find_one(
        {"_id": result.inserted_id}
    )

def get_notifications():
    return notification_collection.find()

def get_notification(notification_id):
    return notification_collection.find_one(
        {"_id": ObjectId(notification_id)}
    )

def get_user_notification(user_id, notification_id,):
    return notification_collection.find_one({
        "user_id": user_id,
        "_id": ObjectId(notification_id)

    })

def serialize_notification(notification):
    notification["id"] = str(notification.pop("_id"))

    return notification