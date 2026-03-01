import tkinter as tk
from tkinter import ttk, messagebox
from UI_functions import nav_bar, pagination
from User import Admin, RegularUser
from UserRepository import UserRepository
from QuizService import QuizService
from Quiz import Quiz
from User import User
from Question import MultipleChoiceQuestion,OpenAnswerQuestion
from typing import List, Optional, Union, Literal
from bson import ObjectId

class AdminPanel:

    QUIZ_PER_PAGE = 8
    USER_PER_PAGE = 9
    QUESTIONS_PER_PAGE = 8

    def __init__(self, root, player: Admin = None):
        self.root = root
        self.player = player
        self.root.title("Admin")
        self.root.state("zoomed")
        self.root.config(bg="white")
        self.current_quiz_page = 0
        self.current_table_page = 0
        self.current_user_page = 0
        self.number_of_quizzes = 0
        self.number_of_users = 0
        self.number_of_questions = 0
        self.quizzes = []
        self.users = []
        self.questions_table = []

        self.show_quizzes()

        # Top meni
    def create_top_menu(self):
        self.top_frame = tk.Frame(self.root)
        self.top_frame.pack(fill="x")

        self.quiz_btn = tk.Button(self.top_frame, text="Quiz",font=("Arial", 20, "bold"), bg="#3a6ea5", fg="white", relief="flat",padx=20, pady=15,  command=self.show_quizzes)
        self.quiz_btn.pack(side="left", fill="x", expand=True)

        self.user_btn = tk.Button(self.top_frame, text="Users",font=("Arial", 20, "bold"), bg="#3a6ea5", fg="white", relief="flat",padx=20, pady=15, command=self.show_users)
        self.user_btn.pack(side="right", fill="x", expand=True)
   

        # Main frame
    def create_main_frame(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)
############
### USERS      
############
    def show_users(self):
        
        self.number_of_users = UserRepository.get_number_of_users()

        for widget in self.root.winfo_children():
            widget.destroy()
        self.current_user_page = 0
        nav_bar(self.root,self.player)
        self.create_top_menu()
        self.create_main_frame()
        self.quiz_btn.config(state="normal", bg="#3a6ea5")
        self.user_btn.config(state="disabled", bg="#2f5074")
        self.populate_user_page()


    def populate_user_page(self):

        self.users = UserRepository.get_users(limit=AdminPanel.USER_PER_PAGE, offset=self.current_user_page*AdminPanel.USER_PER_PAGE)
        grid_frame = tk.Frame(self.main_frame)
        grid_frame.pack()

        
        start = 0
        end = AdminPanel.USER_PER_PAGE
        for idx, user in enumerate(self.users[start:end], start=0):
            row, col = divmod(idx, 3)
            block = self.create_user_block(grid_frame, user)
            block.grid(row=row, column=col, padx=10, pady=10)

        # Paginacija
        pag_frame = tk.Frame(self.main_frame)
        pag_frame.pack(pady=10)
        pagination(
            pagination_frame=pag_frame,
            callback_prev_page=lambda: self.prev_page(isUser=True),
            callback_next_page=lambda: self.next_page(isUser=True),
            page=self.current_user_page,
            size=self.number_of_users,
            per_page=AdminPanel.USER_PER_PAGE
        )

    def create_user_block(self, parent, user : Optional[Union[Admin, RegularUser]] = None):
        frame = tk.Frame(parent, bg="#f1f6f9",   bd=0, highlightthickness=5,highlightbackground="#3a6ea5", relief="ridge", width=350, height=200)
        frame.grid_propagate(False)

        inner = tk.Frame(frame, bg="#f1f6f9")
        inner.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(inner, text=f"{user.username}", font=("Arial", 14, "bold"), bg="#f1f6f9").pack(anchor="center")
        tk.Label(inner, text=f"Ime: {user.first_name}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
        tk.Label(inner, text=f"Prezime: {user.last_name}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
        tk.Label(inner, text=f"Email: {user.email}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
        tk.Label(inner, text=f"Created at: {user.created_at}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")
        tk.Label(inner, text=f"Admin: {"YES" if user.admin == True else "NO"}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")


        self.delete_btn(isUser = True, frame = frame, user = user, user_callback = self.show_users)

        return frame
    

############
### QUIZZES      
############


    def show_quizzes(self):
        self.number_of_quizzes = QuizService.count_quizzes()
        for widget in self.root.winfo_children():
            widget.destroy()
        self.current_quiz_page = 0
        nav_bar(self.root,self.player)
        self.create_top_menu()
        self.create_main_frame()
        self.quiz_btn.config(state="disabled", bg="#2f5074")
        self.user_btn.config(state="normal", bg="#3a6ea5")
        self.populate_quiz_page()

    def populate_quiz_page(self):
        self.quizzes = QuizService.get_quizzes(limit=AdminPanel.QUIZ_PER_PAGE, offset=self.current_quiz_page*AdminPanel.QUIZ_PER_PAGE)

        grid_frame = tk.Frame(self.main_frame)
        grid_frame.pack()

        new_quiz_frame = self.create_quiz_block(grid_frame, new=True)
        new_quiz_frame.grid(row=0, column=0, padx=10, pady=10)


        for idx, quiz in enumerate(self.quizzes, start=1):
            row, col = divmod(idx, 3)
            block = self.create_quiz_block(grid_frame, quiz)
            block.grid(row=row, column=col, padx=10, pady=10)
        
        pag_frame = tk.Frame(self.main_frame)
        pag_frame.pack(pady=10)
        pagination(
            pagination_frame=pag_frame,
            callback_prev_page=lambda: self.prev_page(isQuiz=True),
            callback_next_page=lambda: self.next_page(isQuiz=True),
            page=self.current_quiz_page,
            size=self.number_of_quizzes,
            per_page=AdminPanel.QUIZ_PER_PAGE
        )



    def create_quiz_block(self, parent, quiz: Optional[Quiz] = None, new: bool = False):
        frame = tk.Frame(parent, bg="#f1f6f9",  bd=0, highlightthickness=5,highlightbackground="#3a6ea5", relief="ridge", width=350, height=200)
        frame.grid_propagate(False)

        inner = tk.Frame(frame, bg="#f1f6f9")
        inner.place(relx=0.5, rely=0.5, anchor="center")
        if new:
            tk.Label(inner, text="NEW QUIZ", font=("Arial", 12, "bold")).pack(pady=10)
            tk.Button(inner, text="+",font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge", bd = 3, padx=10, pady=5, command=self.add_quiz_popup).pack(pady=10)
        else:
            tk.Label(inner, text=f"{quiz.quiz_name}", font=("Arial", 14, "bold"), bg="#f1f6f9").pack(anchor="center")
            tk.Label(inner, text=f"Kategorija: {quiz.category}", font=("Arial", 12), bg="#f1f6f9").pack(anchor="center")

            self.delete_btn(isQuiz = True, frame = frame, quiz = quiz, quiz_callback = self.show_quizzes)

            tk.Button(inner, text="Add Question",font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                      command=lambda q=quiz: self.add_question_popup(q)).pack(pady=10)
            tk.Button(inner, text="Modify", font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                      command=lambda q=quiz: self.modify_quiz(q)).pack(pady=10)


        return frame
    

    def add_quiz_popup(self):
        popup = tk.Toplevel(self.root)
        popup.title("New Quiz")
        popup.grab_set()

        tk.Label(popup, text="New Quiz", font=("Arial", 14, "bold")).pack(pady=10)
        self.quiz_form(isAdd = True, frame = popup, callback = self.show_quizzes)


    def add_question_popup(self, quiz: Quiz):
        popup = tk.Toplevel(self.root)

        def btn_handle(popup, quiz: Quiz, type_of_question: Literal["multiple_choice", "open_answer"]):
            if type_of_question == "multiple_choice":
                open_answer_btn.config(state="normal", bg="#3a6ea5")
                multiple_choice_btn.config(state="disabled", bg="#2f5074")
            elif type_of_question == "open_answer":
                multiple_choice_btn.config(state="normal", bg="#3a6ea5")
                open_answer_btn.config(state="disabled", bg="#2f5074")

            for widget in main_add_question_frame.winfo_children():
                widget.destroy()

            tk.Label(main_add_question_frame, text=f"{quiz.quiz_name}", font=("Arial", 14, "bold")).pack()
            tk.Label(main_add_question_frame, text="Add Question").pack()

            self.question_form(
                isAdd=True,
                quiz=quiz,
                popup=popup,
                frame=main_add_question_frame,
                type_of_question=type_of_question
            )

        top_add_question_frame = tk.Frame(popup)
        top_add_question_frame.pack(fill="x")

        multiple_choice_btn = tk.Button(
            top_add_question_frame,
            text="Multiple Choice",
            font=("Arial", 20, "bold"),
            bg="#2f5074", fg="white", relief="flat", padx=20, pady=15,
            state="disabled",
            command=lambda: btn_handle(popup=popup, quiz=quiz, type_of_question="multiple_choice")
        )
        multiple_choice_btn.pack(side="left", fill="x", expand=True)

        open_answer_btn = tk.Button(
            top_add_question_frame,
            text="Open Answer",
            font=("Arial", 20, "bold"),
            bg="#3a6ea5", fg="white", relief="flat", padx=20, pady=15,
            command=lambda: btn_handle(popup=popup, quiz=quiz, type_of_question="open_answer")
        )
        open_answer_btn.pack(side="right", fill="x", expand=True)

        main_add_question_frame = tk.Frame(popup, padx=10, pady=10)
        main_add_question_frame.pack(fill="both", expand=True)

        btn_handle(popup=popup, quiz=quiz, type_of_question="multiple_choice")

        popup.title(f"Add Question - {quiz.quiz_name}")
        popup.grab_set()

    def modify_quiz(self, quiz: Quiz):
        self.current_table_page_multiple_choice = 0
        self.current_table_page_open_answer = 0

        for widget in self.main_frame.winfo_children():
            widget.destroy()

        top_bar = tk.Frame(self.main_frame, bg="#3a6ea5")
        top_bar.pack(fill="x")

        back_btn = tk.Button(top_bar, text="← Back", font=("Arial", 12, "bold"),
                            bg="#3a6ea5", fg="white", relief="flat",
                            command=self.show_quizzes)
        back_btn.pack(side="left", padx=10, pady=5)

        tk.Label(top_bar, text=f"Modify Quiz - {quiz.quiz_name}",
                font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white").pack(side="left", padx=20)

        self.quiz_form(isModify = True, frame = self.main_frame, quiz = quiz, callback = self.show_quizzes)

        self.top_add_question_frame = tk.Frame(self.main_frame)
        self.top_add_question_frame.pack(fill="x")

        self.multiple_choice_btn = tk.Button(
            self.top_add_question_frame,
            text="Multiple Choice",
            font=("Arial", 20, "bold"),
            bg="#2f5074", fg="white", relief="flat", padx=20, pady=15,
            state="disabled",
            command=lambda: self.show_questions_table(quiz=quiz, type_of_question="multiple_choice")
        )
        self.multiple_choice_btn.pack(side="left", fill="x", expand=True)

        self.open_answer_btn = tk.Button(
            self.top_add_question_frame,
            text="Open Answer",
            font=("Arial", 20, "bold"),
            bg="#3a6ea5", fg="white", relief="flat", padx=20, pady=15,
            command=lambda: self.show_questions_table(quiz=quiz, type_of_question="open_answer")
        )
        self.open_answer_btn.pack(side="right", fill="x", expand=True)
        

        self.show_questions_table(quiz,"multiple_choice")


    def show_questions_table(self, quiz: Quiz, type_of_question: Literal["multiple_choice", "open_answer"] = "multiple_choice"):
        if type_of_question == "multiple_choice":
                self.open_answer_btn.config(state="normal", bg="#3a6ea5")
                self.multiple_choice_btn.config(state="disabled", bg="#2f5074")
        elif type_of_question == "open_answer":
                self.multiple_choice_btn.config(state="normal", bg="#3a6ea5")
                self.open_answer_btn.config(state="disabled", bg="#2f5074")

        self.populate_questions_table(quiz,type_of_question)
        


    def populate_questions_table(self, quiz: Quiz, type_of_question: Literal["multiple_choice", "open_answer"] = "multiple_choice"):

        
        for widget in self.main_frame.winfo_children():
            if isinstance(widget, tk.Frame) and getattr(widget, "is_table", False):
                widget.destroy()

        table_frame = tk.Frame(self.main_frame, bg="white")
        table_frame.is_table = True
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        if type_of_question == "multiple_choice":
            offset = self.current_table_page_multiple_choice * AdminPanel.QUESTIONS_PER_PAGE
            headers = ["Row", "Question", "A1", "A2", "A3", "A4", "Correct", "Action"]
            rows : list[MultipleChoiceQuestion] = quiz.load_multiple_choice_questions(AdminPanel.QUESTIONS_PER_PAGE, offset)
            for col, text in enumerate(headers):
                lbl = tk.Label(
                    table_frame, text=text, font=("Arial", 12, "bold"),
                    bg="#3a6ea5", fg="white", padx=5, pady=5
                )
                lbl.grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

            for idx, question in enumerate(rows, start=1):
                real_index = idx + offset


                tk.Label(table_frame, text=str(real_index), font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=0, sticky="nsew", padx=1, pady=1)

                tk.Label(table_frame, text=question.text, font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=1, sticky="nsew", padx=1, pady=1)
                
                for i in range(4):
                    tk.Label(table_frame, text=question.answers[i]["text"], font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=i+2, sticky="nsew", padx=1, pady=1)
                    if(question.answers[i]["is_correct"]==True):
                        tk.Label(table_frame, text=i+1, font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=6, sticky="nsew", padx=1, pady=1)

                action_frame = tk.Frame(table_frame, bg="#f5f5f5")
                action_frame.grid(row=idx, column=7, sticky="nsew", padx=1, pady=1)

                tk.Button(action_frame, text="Modify", font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3,
                        command=lambda question=question, quiz = quiz: self.modify_question_popup(question,quiz, lambda: self.show_questions_table(quiz),type_of_question = "multiple_choice")
                        ).pack(side="left", fill="x", expand=True, padx=(5, 5),pady=(5, 5))
                tk.Button(action_frame, text="Delete", font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3,
                        command=lambda question_id=question.id, quiz_id = quiz.quiz_id: delete_question_handle(question_id = question_id, quiz = quiz, callback = lambda: self.modify_quiz(quiz),type_of_question = "multiple_choice")
                        ).pack(side="left", fill="x", expand=True, padx=(5, 5),pady=(5, 5))
                def delete_question_handle(question_id : ObjectId, quiz : Quiz, callback=None, type_of_question = None):
                    if messagebox.askyesno("Confirm", "Are you sure you want to delete this question?"):
                        if type_of_question is not None:
                            success = self.player.delete_question(question_id, quiz.quiz_id, type_of_question)
                        if success:
                            messagebox.showinfo("Deleted", "Question deleted successfully.")
                            if type_of_question == "multiple_choice":
                                quiz.multiple_choice_question_count-=1
                            elif type_of_question == "open_answer":
                                quiz.open_answer_question_count-=1
                        else:
                            messagebox.showwarning("Not Found", "Question not found in database.")
                        if callback is not None:
                            callback()
            
            pag_frame = tk.Frame(table_frame, bg="white")
            pag_frame.grid(row=len(rows) + 1, column=0, columnspan=len(headers), pady=10)

            pagination(
                pagination_frame=pag_frame,
                callback_prev_page=lambda: self.prev_page(isQuestions=True, quiz=quiz,type_of_question=type_of_question),
                callback_next_page=lambda: self.next_page(isQuestions=True, quiz=quiz,type_of_question=type_of_question),
                page=self.current_table_page_multiple_choice,
                size=quiz.multiple_choice_question_count,
                per_page=AdminPanel.QUESTIONS_PER_PAGE
            )

            for col in range(len(headers)):
                table_frame.grid_columnconfigure(col, weight=1)

        elif type_of_question == "open_answer":
            offset = self.current_table_page_open_answer * AdminPanel.QUESTIONS_PER_PAGE
            headers = ["Row", "Question", "Correct Answers", "Action"]
            rows : list[OpenAnswerQuestion] = quiz.load_open_answer_questions(AdminPanel.QUESTIONS_PER_PAGE, offset)
            for col, text in enumerate(headers):
                lbl = tk.Label(
                    table_frame, text=text, font=("Arial", 12, "bold"),
                    bg="#3a6ea5", fg="white", padx=5, pady=5
                )
                lbl.grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

            for idx, question in enumerate(rows, start=1):
                real_index = idx + offset


                tk.Label(table_frame, text=str(real_index), font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=0, sticky="nsew", padx=1, pady=1)

                tk.Label(table_frame, text=question.text, font=("Arial", 12),
                        bg="#f5f5f5").grid(row=idx, column=1, sticky="nsew", padx=1, pady=1)
                
                tk.Label(table_frame, text=question.open_question_answers_to_String(), font=("Arial", 12),
                    bg="#f5f5f5").grid(row=idx, column=2, sticky="nsew", padx=1, pady=1)

                action_frame = tk.Frame(table_frame, bg="#f5f5f5")
                action_frame.grid(row=idx, column=3, sticky="nsew", padx=1, pady=1)

                tk.Button(action_frame, text="Modify", font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3,
                        command=lambda question=question, quiz = quiz: self.modify_question_popup(question,quiz, lambda: self.show_questions_table(quiz),type_of_question = "open_answer")
                        ).pack(side="left", fill="x", expand=True, padx=(5, 5),pady=(5, 5))
                tk.Button(action_frame, text="Delete", font=("Arial", 12, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3,
                        command=lambda question_id=question.id, quiz_id = quiz.quiz_id: delete_question_handle(question_id = question_id, quiz_id = quiz_id, callback = lambda: self.modify_quiz(quiz), type_of_question = "open_answer")
                        ).pack(side="left", fill="x", expand=True, padx=(5, 5),pady=(5, 5))
                def delete_question_handle(question_id : ObjectId, quiz_id : ObjectId, callback=None, type_of_question = None):
                    if messagebox.askyesno("Confirm", "Are you sure you want to delete this question?"):
                        if type_of_question is not None:
                            success = self.player.delete_question(question_id, quiz.quiz_id, type_of_question)
                        if success:
                            messagebox.showinfo("Deleted", "Question deleted successfully.")
                            if type_of_question == "multiple_choice":
                                quiz.multiple_choice_question_count-=1
                            elif type_of_question == "open_answer":
                                quiz.open_answer_question_count-=1
                        else:
                            messagebox.showwarning("Not Found", "Question not found in database.")
                        if callback is not None:
                            callback()


            


            pag_frame = tk.Frame(table_frame, bg="white")
            pag_frame.grid(row=len(rows) + 1, column=0, columnspan=len(headers), pady=10)

            pagination(
                pagination_frame=pag_frame,
                callback_prev_page=lambda: self.prev_page(isQuestions=True, quiz=quiz, type_of_question=type_of_question),
                callback_next_page=lambda: self.next_page(isQuestions=True, quiz=quiz, type_of_question=type_of_question),
                page=self.current_table_page_open_answer,
                size=quiz.open_answer_question_count,
                per_page=AdminPanel.QUESTIONS_PER_PAGE
            )

            for col in range(len(headers)):
                table_frame.grid_columnconfigure(col, weight=1)


    def modify_question_popup(self, q : Optional[Union[MultipleChoiceQuestion, OpenAnswerQuestion]],quiz, refresh_func,type_of_question):
        popup = tk.Toplevel(self.root)
        popup.title("Modify Question")
        popup.grab_set()
        tk.Label(popup, text="Modify Question", font=("Arial", 14, "bold")).pack(pady=5)

        self.question_form(isModify = True, frame = popup,popup = popup, question = q, callback = refresh_func,type_of_question = type_of_question)

    def delete_btn(self, quiz: Optional[Quiz] = None, user : Optional[User] = None, isQuiz = False, isUser = False, frame = None, quiz_callback = None, user_callback = None):

        if isQuiz == True and frame is not None and quiz.quiz_id is not None and quiz_callback is not None:
            delete_btn = tk.Button(frame ,font=("Arial", 16, "bold"), text="X", fg="white", bg="#3a6ea5",relief="flat", command=lambda qid= quiz.quiz_id: delete_quiz_handle(qid, quiz_callback))
            delete_btn.place(relx=1.0, rely=0.0, anchor="ne")
        elif isUser == True and frame is not None and user.user_id is not None and user_callback is not None:
            delete_btn = tk.Button(frame, font=("Arial", 16, "bold"), text="X", fg="white", bg="#3a6ea5",relief="flat", command=lambda uid = user.user_id: delete_user_handle(uid, user_callback))
            delete_btn.place(relx=1.0, rely=0.0, anchor="ne")
        def delete_quiz_handle(qid : ObjectId, callback):
            if messagebox.askyesno("Confirm", "Are you sure you want to delete this quiz?"):
                
                res = self.player.delete_quiz(qid)
                if res["quiz_deleted"]:
                    messagebox.showinfo("Deleted",f"Quiz deleted successfully (removed {res['questions_deleted']} questions and {res['scores_deleted']} scores).")
                else:
                    messagebox.showwarning("Not Found", "Quiz not found in database.")
                if callback is not None:
                    callback()
        def delete_user_handle(user_id : ObjectId, callback):
            if messagebox.askyesno("Confirm", "Are you sure you want to delete this user?"):
                res = self.player.delete_user(user_id)
                if res["user_deleted"]:
                    messagebox.showinfo("Deleted", f"User deleted successfully (also removed {res['scores_deleted']} related scores).")
                else:
                    messagebox.showwarning("Not Found", "User not found in database.")
                if callback is not None:
                    callback()

            

################
### PAGGINATION 
################    
   
    def prev_page(self, isUser=False, isQuiz=False, isQuestions = False, quiz = None, type_of_question = None):
        if isUser == True or isQuiz == True:
            for widget in self.main_frame.winfo_children():
                widget.destroy()

        if isQuiz == True:
            self.current_quiz_page -= 1
            self.populate_quiz_page()
        elif isUser == True:
            self.current_user_page -= 1
            self.populate_user_page()
        elif isQuestions == True and quiz and type_of_question is not None:
            if type_of_question == "multiple_choice":
                self.current_table_page_multiple_choice -= 1
            elif type_of_question == "open_answer":
                self.current_table_page_open_answer -= 1
            self.populate_questions_table(quiz,type_of_question)

    def next_page(self, isUser=False, isQuiz=False, isQuestions = False, quiz = None, type_of_question = None):
        if isUser == True or isQuiz == True:
            for widget in self.main_frame.winfo_children():
                widget.destroy()

        if isQuiz == True:
            self.current_quiz_page += 1
            self.populate_quiz_page()
        elif isUser == True:
            self.current_user_page += 1
            self.populate_user_page()
        elif isQuestions == True and quiz and type_of_question is not None:
            if type_of_question == "multiple_choice":
                self.current_table_page_multiple_choice += 1
            elif type_of_question == "open_answer":
                self.current_table_page_open_answer += 1
            self.populate_questions_table(quiz,type_of_question)
################
################
################
    def question_form(self, type_of_question : Optional[Literal["multiple_choice", "open_answer"]] = "multiple_choice", isAdd : bool = False, frame = None, quiz : Quiz = None, popup = None,  question : Optional[Union[MultipleChoiceQuestion, OpenAnswerQuestion]] = None, callback = None, isModify = False):
        btnText = "Save" if isModify == True else "Submit"
        if frame is not None:
            if type_of_question == "multiple_choice":
                form = tk.Frame(frame, bg = "white")
                form.pack(padx=10, pady=10, fill="x")
                # Question
                tk.Label(form, text="Question", bg="white", font=("Arial", 14)).grid(row=0, column=0, sticky="w", pady=5)
                question_entry = tk.Entry(form, font=("Arial", 14))
                if isModify == True and question is not None:
                    question_entry.insert(0, question.text)
                question_entry.grid(row=0, column=1, pady=5)
                # Answers
                answers = []
                for i in range(4):
                    tk.Label(form, text=f"Answer {i+1}", bg="white", font=("Arial", 14)).grid(row=i+1, column=0, sticky="w", pady=5)
                    e = tk.Entry(form, font=("Arial", 14))
                    if isModify == True and question is not None:
                        e.insert(0, question.answers[i]["text"])
                    e.grid(row=i+1, column=1, pady=5)
                    answers.append(e)
                    if isModify == True and question is not None:
                        if(question.answers[i]["is_correct"]==True):
                            # Correct answer dropdown
                            tk.Label(form, text="Correct Answer", bg="white", font=("Arial", 14)).grid(row=5, column=0, sticky="w", pady=5)
                            correct_dropdown = ttk.Combobox(
                                form, values=["1", "2", "3", "4"], state="readonly"
                            )
                            correct_dropdown.grid(row=5, column=1, pady=5)
                            correct_dropdown.current(i)
                    else:
                        tk.Label(form, text="Correct Answer", bg="white", font=("Arial", 14)).grid(row=5, column=0, sticky="w", pady=5)
                        
                        correct_dropdown = ttk.Combobox(
                                form, values=["1", "2", "3", "4"], state="readonly"
                            )
                        correct_dropdown.grid(row=5, column=1, pady=5)
                        correct_dropdown.current(0)
                if isModify == True and question is not None and callback is not None:
                    function = lambda : modify_multiple_choice_question_handle(question.id, question_entry.get(), [a.get() for a in answers], int(correct_dropdown.get()), popup, callback)
                    def modify_multiple_choice_question_handle(question_id, question_text, answers, correct_answer,popup,callback):
                        success = self.player.modify_multiple_choice_question(question_id, question_text, answers, correct_answer)

                        if success:
                            messagebox.showinfo("Updated", "Question updated successfully.")
                        else:
                            messagebox.showinfo("No Change", "No question was updated")
                        if popup is not None:
                            popup.destroy()
                        if callback is not None:
                            callback()
                    tk.Button(form, text = btnText, font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                        command=function).grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")
                elif isAdd == True and quiz is not None and popup is not None:
                    function = lambda : add_multiple_choice_question_handle(question_entry.get(), [a.get() for a in answers], int(correct_dropdown.get()), quiz.quiz_id, popup)
                    def add_multiple_choice_question_handle(question_text: str, answers: list, correct_answer: int, quiz_id: ObjectId = None, popup=None):
                        success = self.player.add_multiple_choice_question(question_text,answers,correct_answer,quiz_id)
                        if success:
                            messagebox.showinfo("Added", "Multiple choice question added successfully.")
                            quiz.multiple_choice_question_count+=1
                        else:
                            messagebox.showwarning("Error", "Problem with adding multiple choice question")
                        if popup is not None:
                            popup.destroy()

                    tk.Button(form, text = btnText, font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                            command=function).grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")

                form.grid_columnconfigure(1, weight=1)
                form.grid_columnconfigure(0, weight=0)
                

                
            elif type_of_question == "open_answer":
                form = tk.Frame(frame, bg = "white")
                form.pack(padx=10, pady=10, fill="x")

                # Question
                tk.Label(form, text="Question", bg="white", font=("Arial", 14)).grid(row=0, column=0, sticky="w", pady=5)
                question_entry = tk.Entry(form, font=("Arial", 14))
                if isModify == True and question is not None:
                    question_entry.insert(0, question.text)
                question_entry.grid(row=0, column=1, pady=5)
                tk.Label(form, text="Answers(use '/' to separate the answers)", bg="white", font=("Arial", 14)).grid(row=1, column=0, sticky="w", pady=5)
                open_question_answers = tk.Entry(form, font=("Arial", 14))
                if isModify == True and question is not None:
                    open_question_answers.insert(0, question.open_question_answers_to_String())
                open_question_answers.grid(row=1, column=1, pady=5)
                if isAdd == True and quiz is not None and popup is not None:
                    function = lambda : add_open_answer_question_handle(question_entry.get(), open_question_answers.get(), quiz.quiz_id, popup)
                    def add_open_answer_question_handle(question_text: str, correct_open_answer: str, quiz_id: ObjectId,popup):
                        success = self.player.add_open_answer_question(question_text,correct_open_answer,quiz_id)
                        if success:
                            messagebox.showinfo("Added", "Open answer question added successfully.")
                            quiz.open_answer_question_count+=1
                        else:
                            messagebox.showwarning("Error", "Problem with adding open answer question")
                        if popup is not None:
                            popup.destroy()
                elif isModify == True and question is not None and callback is not None and popup is not None:
                    function = lambda : modify_open_answer_question_handle(question.id, question_entry.get(), open_question_answers.get(), popup, callback)
                    def modify_open_answer_question_handle(question_id, question_text, correct_answers,popup,callback):
                        success = self.player.modify_open_answer_question(question_id, question_text, correct_answers)
                        if success:
                            messagebox.showinfo("Updated", "Question updated successfully.")
                        else:
                            messagebox.showinfo("No Change", "No question was updated")
                        if popup is not None:
                            popup.destroy()
                        if callback is not None:
                            callback()
                tk.Button(form, text = btnText, font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                        command=function).grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")
                form.grid_columnconfigure(1, weight=1)
                form.grid_columnconfigure(0, weight=0)
                

    def quiz_form(self, quiz: Optional[Quiz] = None, isModify = False, isAdd = False, frame = None, callback = None):
            btnText = "Save" if isModify == True else "Submit"
            
            if(frame is not None and callback is not None):
                form = tk.Frame(frame, bg="white")
                form.pack(padx=10, pady=10, fill="x")

                # Quiz name & category
                tk.Label(form, text="Quiz Name", bg="white", font=("Arial", 14)).grid(row=0, column=0, sticky="w", pady=5)
                name_entry = tk.Entry(form, font=("Arial", 14))
                if isModify == True and quiz is not None:
                    name_entry.insert(0, quiz.quiz_name)
                name_entry.grid(row=0, column=1, pady=5, sticky="ew")

                tk.Label(form, text="Category", bg="white", font=("Arial", 14)).grid(row=1, column=0, sticky="w", pady=5)
                cat_entry = tk.Entry(form, font=("Arial", 14))
                if isModify == True and quiz is not None:
                    cat_entry.insert(0, quiz.category)
                cat_entry.grid(row=1, column=1, pady=5, sticky="ew")
                if isModify == True and quiz is not None:
                    function = lambda : update_quiz_handle( name_entry.get(), cat_entry.get(), callback,quiz.quiz_id)
                elif isAdd == True:
                    function = lambda : add_new_quiz_handle(name_entry.get(), cat_entry.get(), frame, callback)
                # Submit button
                tk.Button(form, text = btnText, font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                        command= function).grid(row=2, column=0, columnspan=2, pady=10, sticky="ew")
                form.grid_columnconfigure(1, weight=1)
                form.grid_columnconfigure(0, weight=0)
            def add_new_quiz_handle(name, category, popup, callback):
                self.player.add_new_quiz(name, category)
                if popup is not None:
                    popup.destroy()
                if callback is not None:
                    callback()
            def update_quiz_handle(name, category, callback, quiz_id : ObjectId = None):
                success = self.player.update_quiz(name, category, quiz_id)
                if success:
                    messagebox.showinfo("Updated", "Quiz updated successfully")
                else:
                    messagebox.showinfo("No Change", "No quiz was updated")
                if callback is not None:
                    callback()
