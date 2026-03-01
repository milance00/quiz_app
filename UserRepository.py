from db import get_connection
from db_manager_admin import fetch_number_of_users,fetch_users
from User import UserFactory

class UserRepository:
    def __init__(self):
        self.db = get_connection()

    def find_by_username(self, username):
        return self.db.users.find_one({"username": username})

    def save(self, user_dict):
        return self.db.users.insert_one(user_dict)
    
    
    @staticmethod
    def get_number_of_users():
        return fetch_number_of_users()
    @staticmethod
    def get_users(limit,offset):
        users = fetch_users(limit,offset)
        return [UserFactory.create_user(s) for s in users]