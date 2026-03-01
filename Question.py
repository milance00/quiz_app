from bson import ObjectId
from typing import List, Dict, Any
from abc import ABC, abstractmethod

class Question(ABC):
    def __init__(self, id, quiz_id, text):
        self.id = id
        self.quiz_id = quiz_id
        self.text = text

    @abstractmethod
    def check_answer(self, user_input):
        pass


class MultipleChoiceQuestion(Question):
    def __init__(self, id: ObjectId, quiz_id: ObjectId, text: str, answers: List[Dict[str, Any]]):
        super().__init__(id, quiz_id, text)
        self.answers = answers

    def check_answer(self, user_input):
        if 0 <= user_input < len(self.answers):
            return self.answers[user_input]["is_correct"]
        return False


class OpenAnswerQuestion(Question):
    def __init__(self, id, quiz_id, text, open_question_answers):
        super().__init__(id, quiz_id, text)
        self.open_question_answers = open_question_answers

    def check_answer(self, user_input):
        return user_input.strip().lower() in [ans.lower() for ans in self.open_question_answers]
    def open_question_answers_to_String(self):
        result = "/".join(self.open_question_answers)
        return result


class QuestionFactory:
    @staticmethod
    def create(question_data):
        if question_data["type"] == "multiple_choice":
            return MultipleChoiceQuestion(
                id=ObjectId(question_data["_id"]),
                quiz_id=ObjectId(question_data["quiz_id"]),
                text=question_data["question_text"],
                answers=question_data.get("answers", [])
            )
        elif question_data["type"] == "open_answer":
            return OpenAnswerQuestion(
                id=ObjectId(question_data["_id"]),
                quiz_id=ObjectId(question_data["quiz_id"]),
                text=question_data["question_text"],
                open_question_answers=question_data.get("open_question_answers", [])
            )
        else:
            raise ValueError(f"Unknown question type: {question_data['type']}")

