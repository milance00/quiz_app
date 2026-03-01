from abc import ABC, abstractmethod
from QuizService import QuizService
from bson import ObjectId

class User(ABC):
    def __init__(self, user_id, username, password, first_name, last_name, email, created_at, admin):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.created_at= created_at
        self.admin = admin
    @abstractmethod
    def role(self):
        pass

class Admin(User):
    def __init__(self, user_id, username, password, first_name, last_name, email, created_at, admin):
        super().__init__(user_id, username, password, first_name, last_name, email, created_at, admin)

    def role(self):
        return "Admin"

    def add_new_quiz(self, name, category):
        QuizService.add_new_quiz(name, category, player = self)
    def update_quiz(self, name, category, quiz_id : ObjectId):
        return QuizService.update_quiz(name, category,quiz_id, player = self)
    def add_multiple_choice_question(self, question_text: str, answers: list, correct_answer: int, quiz_id: ObjectId):
        return QuizService.add_multiple_choice_question(question_text,answers,correct_answer,quiz_id, player = self)
    def add_open_answer_question(self, question_text: str, correct_open_answer: str, quiz_id: ObjectId):
        return QuizService.add_open_answer_question(question_text,correct_open_answer,quiz_id, player = self)
    def modify_multiple_choice_question(self, question_id : ObjectId, question_text, answers, correct_answer):
        return QuizService.modify_multiple_choice_question(question_id, question_text, answers, correct_answer, player = self)
    def modify_open_answer_question(self, question_id : ObjectId, question_text, correct_answers):
        return QuizService.modify_open_answer_question(question_id, question_text, correct_answers, player = self)
    def delete_quiz(self, quiz_id : ObjectId):
        return QuizService.delete_quiz(quiz_id, player = self)
    def delete_question(self, question_id : ObjectId, quiz_id : ObjectId, type_of_question : str):
        return QuizService.delete_question(question_id, quiz_id, type_of_question, player = self)
    def delete_user(self, user_id: ObjectId):
        return QuizService.delete_user(user_id, player = self)

        




    def add_quiz_question(self, quiz_manager, question_id, question, answer_1, answer_2, answer_3, answer_4, correct_answer, quiz_id):
        quiz_manager.add_quiz_question(question_id, question, answer_1, answer_2, answer_3, answer_4, correct_answer, quiz_id)

    def delete_quiz_question(self, quiz_manager, quiz_name, questions_id):
        quiz_manager.delete_quiz_question(quiz_name, questions_id)

    def modify_quiz(self, quiz_manager, quiz_name, quiz_category, quiz_id):
        quiz_manager.modify_quiz(quiz_name, quiz_category, quiz_id)

    def modify_quiz_question(self, quiz_manager, question_id, question, answer_1, answer_2, answer_3, answer_4, correct_answer):
        quiz_manager.modify_quiz_question(question_id, question, answer_1, answer_2, answer_3, answer_4, correct_answer)

# === Regular User klasa ===
class RegularUser(User):
    def __init__(self, user_id, username, password, first_name, last_name, email, created_at, admin):
        super().__init__(user_id, username, password, first_name, last_name, email, created_at, admin)
    def role(self):
        return "User"
    
from bson import ObjectId

class UserFactory:
    @staticmethod
    def create_user(user_data):
        if user_data.get("admin", False):
            return Admin(
                ObjectId(user_data["_id"]),
                user_data["username"],
                user_data.get("password"),
                user_data["first_name"],
                user_data["last_name"],
                user_data["email"],
                user_data.get("created_at"),
                user_data["admin"]
            )
        else:
            return RegularUser(
                ObjectId(user_data["_id"]),
                user_data["username"],
                user_data.get("password"),
                user_data["first_name"],
                user_data["last_name"],
                user_data["email"],
                user_data.get("created_at"),
                user_data["admin"]

            )

