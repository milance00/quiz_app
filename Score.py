from bson import ObjectId
from datetime import datetime,timezone

class Score:
    def __init__(self, quiz_data: dict):
        self.user_id : ObjectId = ObjectId(quiz_data["user_id"])
        self.quiz_id : ObjectId = ObjectId(quiz_data["quiz_id"])
        self.username : str = quiz_data["username"]
        self.max_score : int = quiz_data["max_score"]
        self.date: datetime = quiz_data.get("date")

    def __str__(self):
        return f"{self.username}: {self.score}"
