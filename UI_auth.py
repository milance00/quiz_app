import tkinter as tk
from UI_functions import clear_window
from AuthService import AuthService
from tkinter import messagebox


class Auth:

    def __init__(self, root):
        self.root = root
        self.auth_service = AuthService()
        self.show_login_page()

    def show_login_page(self):

        clear_window(self.root)
        self.root.title("Login")
        frame = tk.Frame(self.root, bg="white")
        frame.pack(expand=True)

        tk.Label(frame,bg="white", text="Login", font=("Arial", 32, "bold")).grid(row=0, column=0, columnspan=2, pady=30)

        tk.Label(frame,bg="white", text="Username:", font=("Arial", 14)).grid(row=1, column=0, padx=30, sticky="w")
        username_entry = tk.Entry(frame, font=("Arial", 14), width=30)
        username_entry.grid(row=1, column=1, pady=5, padx=30)

        tk.Label(frame,bg="white", text="Password:", font=("Arial", 14)).grid(row=2, column=0, padx=30, sticky="w")
        password_entry = tk.Entry(frame, font=("Arial", 14), show="*", width=30)
        password_entry.grid(row=2, column=1, pady=15, padx=30)

        def handle_login():
            try:
                user = self.auth_service.login_user(username_entry.get(), password_entry.get())
                if user:
                    from UI_main_page import MainPage
                    MainPage(self.root, user)
                else:
                    messagebox.showerror("Login failed", "Invalid username or password.")
            except ValueError as e:
                messagebox.showerror("Error", str(e))

        tk.Button(frame, text="Login", font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                command=handle_login).grid(row=3, column=0, columnspan=2,padx = 30,pady=10,sticky="ew")

        tk.Button(frame, text="Register", font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                command=lambda: self.show_registration_page()).grid(row=4, column=0, columnspan=2,  padx = 30, sticky="ew")
    
    def show_registration_page(self):
        clear_window(self.root)
        self.root.title("Registration")
        frame = tk.Frame(self.root, bg="white")
        frame.pack(expand=True)

        tk.Label(frame, text="Register", font=("Arial", 32, "bold"), bg="white").grid(row=0, column=0, columnspan=2, pady=30)

        labels = ["Username:", "Password:", "First Name:", "Last Name:", "Email:"]
        entries = {}

        for i, label in enumerate(labels, start=1):
            tk.Label(frame, text=label, font=("Arial", 14), bg="white").grid(row=i, column=0, padx=30, sticky="w")
            ent = tk.Entry(frame, font=("Arial", 14), width=30)
            if label == "Password:":
                ent.config(show="*")
            ent.grid(row=i, column=1, pady=5, padx=30)
            entries[label] = ent

        def handle_register():
            try:
                user = self.auth_service.register_user(
                    entries["Username:"].get(),
                    entries["Password:"].get(),
                    entries["First Name:"].get(),
                    entries["Last Name:"].get(),
                    entries["Email:"].get(),
                )

                if user:
                    messagebox.showinfo("Success", "Registration successful! Please login.")
                    self.show_login_page()
            except ValueError as e:
                messagebox.showerror("Error", str(e))


        tk.Button(frame, text="Register", font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                   command=handle_register).grid(row=len(labels)+1, column=0, columnspan=2, pady=10, padx = 30, sticky="ew")

        tk.Button(frame, text="Back to Login", font=("Arial", 14, "bold"), bg="#3a6ea5", fg="white", relief="ridge",bd = 3, padx=10, pady=5,
                command=lambda: self.show_login_page()).grid(row=len(labels)+2, column=0, columnspan=2,  padx = 30, sticky="ew")
