
from bson import ObjectId
from typing import List
from Question import Question
from db_quiz import fetch_random_questions

class PlayableQuiz:
    def __init__(self, quiz_data: dict):
        self.quiz_id = ObjectId(quiz_data["_id"])
        self.quiz_name = quiz_data["quiz_name"]
        self.category = quiz_data["category"]
        self.users_max_score = quiz_data.get("max_score")

    def load_random_questions(self, limit=20) -> List[Question]:
        return fetch_random_questions(self.quiz_id, limit)