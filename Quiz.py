from bson import ObjectId
from Question import Question, QuestionFactory
from db_manager_admin import fetch_multiple_choice_questions,fetch_open_answer_questions
from typing import List, Optional

class Quiz:
    def __init__(self, quiz_data: dict):
        self.quiz_id: ObjectId = ObjectId(quiz_data["_id"])
        self.quiz_name: str = quiz_data["quiz_name"]
        self.category: str = quiz_data["category"]
        self.multiple_choice_question_count: int = quiz_data["multiple_choice_question_count"]
        self.open_answer_question_count: int = quiz_data["open_answer_question_count"]
        self.questions: Optional[List[Question]] = None
        
    def load_multiple_choice_questions(self, limit, offset) -> List[Question]:
        raw_questions = fetch_multiple_choice_questions(self.quiz_id, limit, offset)
        questions = [QuestionFactory.create(q) for q in raw_questions]
        return questions
    def load_open_answer_questions(self, limit, offset) -> List[Question]:
        raw_questions = fetch_open_answer_questions(self.quiz_id, limit, offset)
        questions = [QuestionFactory.create(q) for q in raw_questions]
        return questions
