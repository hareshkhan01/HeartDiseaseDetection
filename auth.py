
# ⚠️ Replace this with your MongoDB Atlas or local connection string
# client = MongoClient("mongodb+srv://hareshkhan060_db_user:Y5CKYdJIqhjksULf@cluster0.qbsafpu.mongodb.net/")
# client = MongoClient("mongodb+srv://hareshkhan060_db_user:Y5CKYdJIqhjksULf@cluster0.qbsafpu.mongodb.net/")
# auth.py
# auth.py
import os
from pymongo import MongoClient
import bcrypt
from datetime import datetime

MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://hareshkhan060_db_user:Y5CKYdJIqhjksULf@cluster0.qbsafpu.mongodb.net/")
client = MongoClient(MONGO_URI)
db = client["heart_app"]
_users = db["users"]

# Make email unique
_users.create_index("email", unique=True)

def signup_user(email, password, name=None):
    email = email.lower().strip()
    if _users.find_one({"email": email}):
        return False, "Email already registered."

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    user = {
        "email": email,
        "password": hashed,
        "name": name or "",
        "created_at": datetime.utcnow()
    }
    _users.insert_one(user)
    return True, "Account created."

def login_user(email, password):
    email = email.lower().strip()
    user = _users.find_one({"email": email})
    if not user:
        return False, "User not found."

    if bcrypt.checkpw(password.encode(), user["password"]):
        user.pop("password")
        return True, user
    return False, "Incorrect password."
