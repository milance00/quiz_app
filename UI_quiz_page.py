import tkinter as tk
from UI_functions import clear_window
from QuizSession import QuizSession
from Question import MultipleChoiceQuestion,OpenAnswerQuestion
from PlayableQuiz import PlayableQuiz
from User import Admin,RegularUser
from typing import Optional, Union

class QuizPage:
    NUMBER_OF_QUESTIONS = 20

    def __init__(self, root, playable_quiz: PlayableQuiz, player: Optional[Union[Admin, RegularUser]] = None):
        self.root = root
        self.player = player
        self.playable_quiz = playable_quiz
        self.session = QuizSession(self.playable_quiz, limit=QuizPage.NUMBER_OF_QUESTIONS, player = self.player)

        self.show_quiz_question()

    def show_quiz_question(self):
        clear_window(self.root)

        top_bar = tk.Frame(self.root, bg="#3a6ea5")
        top_bar.pack(fill="x")

        from UI_main_page import MainPage
        back_btn = tk.Button(
            top_bar, text="← Back", font=("Arial", 12, "bold"),
            bg="#3a6ea5", fg="white", relief="flat",
            command=lambda: MainPage(self.root, self.player)
        )
        back_btn.pack(side="left", padx=10, pady=5)

        quiz_title = tk.Label(self.root, text=self.playable_quiz.quiz_name, 
                              font=("Arial", 36, "bold"), bg="white", fg="#112d4e")
        quiz_title.pack(pady=20)

        self.main_frame = tk.Frame(self.root, bg="white")
        self.main_frame.pack(fill="x")

        self.render_question()

    def render_question(self):
        clear_window(self.main_frame)

        progress_label = tk.Label(
            self.main_frame,
            text=f"Pitanje {self.session.current_index+1} od {len(self.session.questions)}",
            font=("Arial", 18), bg="white"
        )
        progress_label.pack(pady=5)

        question = self.session.current_question()
        if not question:
            self.end_quiz()
            return

        question_frame = tk.Frame(self.main_frame, bg="#3a6ea5", height=200, width=1200, bd=10, relief="ridge")
        question_frame.pack(pady=40)
        question_frame.pack_propagate(False)
        tk.Label(question_frame, text=question.text, font=("Arial", 24, "bold"), fg="white", bg="#3a6ea5").pack(expand=True)

        answers_frame = tk.Frame(self.main_frame, bg="white")
        answers_frame.pack(expand=True)

        if isinstance(question, MultipleChoiceQuestion):
            left_answers = question.answers[:2]
            right_answers = question.answers[2:]
            
            def make_answer_btn(parent, answer, idx):
                frame = tk.Frame(parent, bg="#3a6ea5", width=550, height=150, bd=10, relief="ridge")
                frame.pack(pady=20)
                frame.pack_propagate(False)
                tk.Button(
                    frame, text=answer["text"],  font=("Arial", 20, "bold"), bg="#3a6ea5", fg="white", width=300, height=120,
                    command=lambda: self.handle_answer(idx)
                ).pack(expand=True)

            left_frame = tk.Frame(answers_frame, bg="white")
            left_frame.grid(row=0, column=0, padx=(0, 50))

            right_frame = tk.Frame(answers_frame, bg="white")
            right_frame.grid(row=0, column=1, padx=(50, 0))

            for idx, a in enumerate(left_answers):
                make_answer_btn(left_frame, a, idx)

            for idx, a in enumerate(right_answers, start=2):
                make_answer_btn(right_frame, a, idx)

        elif isinstance(question, OpenAnswerQuestion):
            entry = tk.Entry(self.main_frame, font=("Arial", 16), width=50)
            entry.pack(pady=20)

            tk.Button(
                self.main_frame, text="Submit", font=("Arial", 16, "bold"),
                bg="#3a6ea5", fg="white",
                command=lambda: self.handle_answer(entry.get())
            ).pack(pady=10)

    def handle_answer(self, user_input):
        self.session.answer_current(user_input)
        if self.session.current_index < len(self.session.questions):
            self.render_question()
        else:
            self.end_quiz()

    def end_quiz(self):
        clear_window(self.root)
        self.session.save_max_score()

        result_frame = tk.Frame(self.root, bg="white")
        result_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            result_frame,
            text=f"Vaš rezultat: {self.session.score} / {len(self.session.questions)}",
            font=("Arial", 28, "bold"),
            fg="#112d4e",
            bg="white"
        ).pack(pady=20)

        from UI_main_page import MainPage
        tk.Button(
            result_frame,
            text="Nazad na početnu",
            font=("Arial", 18, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
            command=lambda: MainPage(self.root, self.player)
        ).pack(pady=10, fill="x")

        tk.Button(
            result_frame,
            text="Ponovi kviz",
            font=("Arial", 18, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
            command=lambda: QuizPage(self.root, self.playable_quiz, self.player)
        ).pack(pady=10, fill="x")
        
