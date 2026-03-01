from db_manager_main import fetch_playable_quizzes_and_max_score, fetch_number_of_playable_quizzes
from db_manager_result import fetch_playable_quizzes, fetch_top_scores
from db_manager_admin import fetch_number_of_quizzes,fetch_quizzes, add_quiz,update_quiz,add_multiple_choice_question,add_open_answer_question,modify_multiple_choice_question,modify_open_answer_question,delete_quiz,delete_question,delete_user
from PlayableQuiz import PlayableQuiz
from Score import Score
from Quiz import Quiz
from bson import ObjectId

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from User import Admin


class QuizService:
    @staticmethod
    def get_playable_quizzes_and_max_score(user_id, limit, offset):
        raw_quizzes = fetch_playable_quizzes_and_max_score(user_id, limit, offset)
        return [PlayableQuiz(q) for q in raw_quizzes]
        
    @staticmethod
    def count_playable_quizzes():
        return fetch_number_of_playable_quizzes()
    
    @staticmethod
    def count_quizzes():
        return fetch_number_of_quizzes()
    
    @staticmethod
    def get_playable_quizzes(limit, offset):
        raw_quizzes = fetch_playable_quizzes(limit, offset)
        return [PlayableQuiz(q) for q in raw_quizzes]
    
    @staticmethod
    def get_top_scores_for_quiz(quiz_id, limit):
        top_scores = fetch_top_scores(quiz_id, limit)
        return [Score(s) for s in top_scores]
    @staticmethod
    def get_quizzes(limit, offset):
        quizzes = fetch_quizzes(limit, offset)
        return [Quiz(q) for q in quizzes]
    @staticmethod
    def add_new_quiz(name, category, player: "Admin" = None):
        if(player is not None):
            add_quiz(name, category)
    @staticmethod
    def update_quiz(name, category,quiz_id : ObjectId = None, player: "Admin" = None):
        if(player is not None):
            return update_quiz(name, category,quiz_id)
    @staticmethod
    def add_multiple_choice_question(question_text: str, answers: list, correct_answer: int, quiz_id: ObjectId = None, player: "Admin" = None):
        if(player is not None):
            return add_multiple_choice_question(question_text,answers,correct_answer,quiz_id)

    @staticmethod
    def add_open_answer_question(question_text: str, correct_open_answer: str, quiz_id: ObjectId = None, player: "Admin" = None):
        if(player is not None):
            correct_answers_list = [w.strip() for w in correct_open_answer.split("/") if w.strip()]
            return add_open_answer_question(question_text,correct_answers_list,quiz_id)
    @staticmethod
    def modify_multiple_choice_question(question_id : ObjectId, question_text, answers, correct_answer, player: "Admin" = None):
        if(player is not None):
            return modify_multiple_choice_question(question_id, question_text, answers, correct_answer)
    @staticmethod
    def modify_open_answer_question(question_id : ObjectId, question_text, correct_answers, player: "Admin" = None):
        if(player is not None):
            correct_answers_list = [w.strip() for w in correct_answers.split("/") if w.strip()]
            return modify_open_answer_question(question_id, question_text, correct_answers_list)
    @staticmethod
    def delete_quiz(quiz_id : ObjectId, player: "Admin" = None):
        if(player is not None):
            return delete_quiz(quiz_id)
    @staticmethod
    def delete_question(question_id : ObjectId, quiz_id: ObjectId, type_of_question:str, player: "Admin" = None):
        if(player is not None):
            return delete_question(question_id,quiz_id,type_of_question) 
    @staticmethod
    def delete_user(user_id, player: "Admin" = None):
        if(player is not None):
            return delete_user(user_id) 


