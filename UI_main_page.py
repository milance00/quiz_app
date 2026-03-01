import tkinter as tk
from UI_functions import nav_bar,pagination
from UI_quiz_page import QuizPage
from QuizService import QuizService
from typing import Optional, Union
from User import Admin,RegularUser

class MainPage:

    PLAYABLE_QUIZZES_PER_PAGE = 6

    def __init__(self, root, player: Optional[Union[Admin, RegularUser]] = None):
        self.root = root
        self.player = player

        self.show_main_page()

    def create_main_frame(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

    def show_main_page(self):

        self.root.title("Quiz")
        self.number_of_playable_quizzes = QuizService.count_playable_quizzes()
        self.current_playable_quizzes_page = 0

        for widget in self.root.winfo_children():
            widget.destroy()
        
        nav_bar(self.root, self.player)
        self.create_main_frame()
        self.populate_main_page()

    def populate_main_page(self):

        playable_quizzes = QuizService.get_playable_quizzes_and_max_score(
        self.player.user_id,
        limit=MainPage.PLAYABLE_QUIZZES_PER_PAGE,
        offset=self.current_playable_quizzes_page * MainPage.PLAYABLE_QUIZZES_PER_PAGE
    )

        grid_frame = tk.Frame(self.main_frame)
        grid_frame.pack()

        
        start = 0
        end = MainPage.PLAYABLE_QUIZZES_PER_PAGE
        for idx, playable_quiz in enumerate(playable_quizzes[start:end], start=0):
            row, col = divmod(idx, 3)
            block = self.create_playable_quiz_block(parent = grid_frame, playable_quiz = playable_quiz, root = self.root, player = self.player)
            block.grid(row=row, column=col, padx=10, pady=10)

        # Paginacija
        pag_frame = tk.Frame(self.main_frame)
        pag_frame.pack(pady=10)

        pagination(
            pagination_frame=pag_frame,
            callback_prev_page=lambda: self.prev_page(),
            callback_next_page=lambda: self.next_page(),
            page=self.current_playable_quizzes_page,
            size=self.number_of_playable_quizzes,
            per_page=MainPage.PLAYABLE_QUIZZES_PER_PAGE
        )

    def create_playable_quiz_block(self,parent = None, playable_quiz = None, root = None, player = None):
        if parent is not None and playable_quiz is not None:
            frame = tk.Frame(parent, bg="#f1f6f9",  bd=0, highlightthickness=5,highlightbackground="#3a6ea5", relief="ridge", width=350, height=200)
            frame.grid_propagate(False)

            inner = tk.Frame(frame, bg="#f1f6f9")
            inner.place(relx=0.5, rely=0.5, anchor="center")

            tk.Label(inner, text=f"{playable_quiz.quiz_name}", font=("Arial", 14, "bold"), bg="#f1f6f9").pack(anchor="center")
            tk.Label(inner, text=f"Kategorija: {playable_quiz.category}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
            tk.Label(inner, text=f"Max score: {playable_quiz.users_max_score}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
            if root is not None and player is not None:
                tk.Button(inner, text="Pokreni kviz",font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                        command=lambda pq=playable_quiz: QuizPage(root, pq, player)).pack(pady=10)

            return frame
        
    def prev_page(self):

        for widget in self.main_frame.winfo_children():
                widget.destroy()
        self.current_playable_quizzes_page -= 1
        self.populate_main_page()

    def next_page(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.current_playable_quizzes_page += 1
        self.populate_main_page()

   