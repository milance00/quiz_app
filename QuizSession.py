
from Question import Question
from db_quiz import  save_score
from typing import List, Optional, Union
from PlayableQuiz import PlayableQuiz
from User import Admin,RegularUser

class QuizSession:
    def __init__(self, playable_quiz: PlayableQuiz, limit: int = 20, player: Optional[Union[Admin, RegularUser]] = None):
        self.quiz = playable_quiz
        self.questions: List[Question] = self.quiz.load_random_questions(limit)
        self.current_index: int = 0
        self.score: int = 0
        self.player = player

    def current_question(self) -> Optional[Question]:
        if self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    def answer_current(self, user_input) -> Optional[Question]:
        question = self.current_question()
        if question and question.check_answer(user_input):
            self.score += 1
        self.current_index += 1
        return question
    def save_max_score(self):
        if self.quiz.users_max_score is None or self.quiz.users_max_score < self.score:
            save_score(self.player.user_id, self.quiz.quiz_id, self.score)