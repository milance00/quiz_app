
import re
from datetime import datetime, timezone
from bson import ObjectId
from User import UserFactory
from PasswordService import PasswordService
from UserRepository import UserRepository

class AuthService:
    def __init__(self, user_repo=None, password_service=PasswordService):
        self.user_repo = user_repo or UserRepository()
        self.password_service = password_service

    def validate_inputs(self, data, is_registration=False):
        if not data.get("username") or not data.get("password"):
            raise ValueError("Username and password required.")

        if is_registration:
            required = ["firstname", "lastname", "email"]
            for field in required:
                if not data.get(field):
                    raise ValueError(f"{field.capitalize()} required.")

            if len(data["password"]) < 6:
                raise ValueError("Password must be at least 6 characters long.")

            if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", data["email"]):
                raise ValueError("Invalid email format.")

        return True

    def register_user(self, username, password, first_name, last_name, email):
        self.validate_inputs(
            {"username": username, "password": password, "firstname": first_name, "lastname": last_name, "email": email},
            is_registration=True
        )

        if self.user_repo.find_by_username(username):
            raise ValueError("Username already exists.")

        hashed_pw = self.password_service.hash_password(password)
        user_data = {
            "username": username,
            "password": hashed_pw,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "created_at": datetime.now(timezone.utc),
            "admin": 0
        }

        self.user_repo.save(user_data)
        return UserFactory.create_user(user_data)

    def login_user(self, username, password):
        self.validate_inputs({"username": username, "password": password})
        user_data = self.user_repo.find_by_username(username)
        if not user_data:
            return None

        if self.password_service.verify_password(password, user_data["password"]):
            return UserFactory.create_user(user_data)
        return None
