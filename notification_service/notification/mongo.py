import os

from pymongo import MongoClient

NOTIFICATIONS_DB=os.environ["NOTIFICATIONS_DB"]
NOTIFICATIONS_HOST=os.environ["NOTIFICATIONS_HOST"]
NOTIFICATIONS_PORT=int(os.environ["NOTIFICATIONS_PORT"])

client = MongoClient(
    host=NOTIFICATIONS_HOST,
    port=int(NOTIFICATIONS_PORT),
)

db=client[NOTIFICATIONS_DB]

notification_collection = db["notifications"]