from pymongo import MongoClient
import os

# You can set your MongoDB URI here or use an environment variable
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

client = MongoClient(MONGO_URI)
db = client["hackphasia_db"]  # You can change the database name as needed

# Example: Access a collection
users_collection = db["users"]

# Example function to insert a user
def insert_user(user_data):
    return users_collection.insert_one(user_data)

# Example function to find a user by email
def find_user_by_email(email):
    return users_collection.find_one({"email": email})
