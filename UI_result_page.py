from UI_functions import pagination,clear_window,nav_bar
import tkinter as tk
from typing import Optional, Union
from User import Admin,RegularUser
from QuizService import QuizService
class ResultPage:

    QUIZZES_PER_PAGE = 5

    def __init__(self, root, player: Optional[Union[Admin, RegularUser]] = None):
        self.root = root
        self.player = player

        self.show_results_page()

    def create_container_frame(self):

        self.container = tk.Frame(self.root, bg="white")
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

    def create_left_frame(self):

        self.left_frame = tk.Frame(self.container, bg="#f0f0f0", width=280)
        self.left_frame.pack(side="left", fill="y", padx=10, pady=10)
        self.left_frame.pack_propagate(False)

    def create_left_quiz_list_frame(self):
        self.quiz_list_frame = tk.Frame(self.left_frame, bg="#f0f0f0")
        self.quiz_list_frame.pack(fill="both", expand=True)

    def create_left_pagination_frame(self):
        self.pagination_frame = tk.Frame(self.left_frame, bg="#f0f0f0")
        self.pagination_frame.pack(pady=10)

    def create_right_frame(self):
        self.right_frame = tk.Frame(self.container, bg="white")
        self.right_frame.pack(side="right", fill="both", expand=True)

    def show_results_page(self):

        clear_window(self.root)
        nav_bar(self.root, self.player)
        self.current_quiz_page = 0
        self.number_of_quizzes = QuizService.count_playable_quizzes()

        self.create_container_frame()

        self.create_left_frame()
        tk.Label(self.left_frame, text="Izaberi kviz", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)
        self.create_left_quiz_list_frame()
        self.create_left_pagination_frame()

        self.create_right_frame()
        self.results_label = tk.Label(self.right_frame, text="Top 10 igrača", font=("Arial", 28, "bold"), fg="#112d4e", bg="white")
        self.results_label.pack(pady=(10, 0))
        self.quiz_name_label = tk.Label(self.right_frame, text="", font=("Arial", 16), fg="#3a6ea5", bg="white")
        self.quiz_name_label.pack(pady=(0, 15))
        self.results_box = tk.Frame(self.right_frame, bg="white")
        self.results_box.pack(pady=10, fill="both", expand=True)

        self.render_quizzes()

    def render_quizzes(self):

        self.quizzes = QuizService.get_playable_quizzes(limit=ResultPage.QUIZZES_PER_PAGE, offset=self.current_quiz_page*ResultPage.QUIZZES_PER_PAGE)

        for widget in self.quiz_list_frame.winfo_children():
            widget.destroy()
        start = 0
        end = ResultPage.QUIZZES_PER_PAGE
        for quiz in self.quizzes[start:end]:
            block = tk.Button(
                self.quiz_list_frame,
                text=quiz.quiz_name,
                font=("Arial", 14, "bold"),
                bg="#3a6ea5", fg="white",
                relief="raised", bd=2,
                padx=10, pady=15,
                command=lambda qid=quiz.quiz_id, qname=quiz.quiz_name: self.update_results(qid, qname)
            )
            block.pack(fill="x", pady=5, padx=15)
        

        for widget in self.pagination_frame.winfo_children():
            widget.destroy()
        
        pagination(pagination_frame = self.pagination_frame, callback_prev_page = lambda: self.prev_page(), callback_next_page = lambda: self.next_page(), page = self.current_quiz_page, size = self.number_of_quizzes, per_page = ResultPage.QUIZZES_PER_PAGE)

    def prev_page(self):

        for widget in self.quiz_list_frame.winfo_children():
                widget.destroy()
        self.current_quiz_page -= 1
        self.render_quizzes()

    def next_page(self):

        for widget in self.quiz_list_frame.winfo_children():
            widget.destroy()
        self.current_quiz_page += 1
        self.render_quizzes()

    def update_results(self,quiz_id,quiz_name):
        for widget in self.results_box.winfo_children():
            widget.destroy()

        self.quiz_name_label.config(text=quiz_name)

        scores = QuizService.get_top_scores_for_quiz(quiz_id,limit = 10)

        if not scores:
            tk.Label(self.results_box, text="Nema rezultata za ovaj kviz.",
                    font=("Arial", 14), bg="white").pack(pady=10)
            return

        table_frame = tk.Frame(self.results_box, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        headers = ["Rank", "Username", "Score"]

        for col, text in enumerate(headers):
            lbl = tk.Label(
                table_frame, text=text,
                font=("Arial", 18, "bold"),
                bg="#3a6ea5", fg="white",
                padx=10, pady=10
            )
            lbl.grid(row=0, column=col, sticky="nsew", pady=5)

        for row_index, row in enumerate(scores, start=1):
            username = row.username
            score = row.max_score

            values = [str(row_index), username, str(score)]
            for col, val in enumerate(values):
                lbl = tk.Label(
                    table_frame, text=val,
                    font=("Arial", 18),
                    bg="#3a6ea5", fg="white",
                    padx=10, pady=10
                )
                lbl.grid(row=row_index, column=col, sticky="nsew", pady=5)

        total_cols = len(headers)
        for col in range(total_cols):
            table_frame.grid_columnconfigure(col, weight=1)


