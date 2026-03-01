def clear_window(root):
    for widget in root.winfo_children():
        widget.destroy()
def nav_bar(root, player):
    import tkinter as tk
    from UI_auth import Auth
    from UI_admin_panel import AdminPanel
    from UI_result_page import ResultPage
    from UI_main_page import MainPage

    navbar = tk.Frame(root, bg="#1e3d59", height=80)
    navbar.pack(fill="x")

    title = tk.Label(navbar, text="KVIZ", font=("Arial", 28, "bold"),
                     fg="white", bg="#1e3d59")
    title.pack(side="left", padx=30, pady=15)

    buttons_frame = tk.Frame(navbar, bg="#1e3d59")
    buttons_frame.pack(side="right", padx=30, pady=15)

    kvizovi_btn = tk.Button(
        buttons_frame, text="KVIZOVI", font=("Arial", 14, "bold"),
        bg="#3a6ea5", fg="white", relief="flat", padx=15, pady=8,
        command=lambda: MainPage(root, player)
    )
    kvizovi_btn.pack(side="left", padx=10)

    rezultati_btn = tk.Button(
        buttons_frame, text="REZULTATI", font=("Arial", 14, "bold"),
        bg="#3a6ea5", fg="white", relief="flat", padx=15, pady=8,
        command=lambda: ResultPage(root, player)
    )
    rezultati_btn.pack(side="left", padx=10)

    if player.role() == "Admin":
        admin_btn = tk.Button(
            buttons_frame, text="ADMIN PANEL", font=("Arial", 14, "bold"),
            bg="#3a6ea5", fg="white", relief="flat", padx=15, pady=8,
            command=lambda: AdminPanel(root, player)
        )
        admin_btn.pack(side="left", padx=10)

    logout_btn = tk.Button(
        buttons_frame, text="IZLOGUJ SE", font=("Arial", 14, "bold"),
        bg="#3a6ea5", fg="white", relief="flat", padx=15, pady=8,
        command=lambda: Auth(root)
    )
    logout_btn.pack(side="left", padx=10)


def pagination(pagination_frame = None,callback_prev_page = None,callback_next_page = None, page = None, size = None, per_page = None):
    
    import tkinter as tk

    if pagination_frame is not None and callback_prev_page is not None and callback_next_page is not None and page is not None and size is not None and per_page is not None:

        prev_btn = tk.Button(
            pagination_frame, text="Previous",
            font=("Arial", 12, "bold"),
            bg="#3a6ea5", fg="white",
            relief="ridge", bd = 3, padx=10, pady=5,
            command=callback_prev_page
        )
        prev_btn.pack(side="left", padx=15)

        next_btn = tk.Button(
            pagination_frame, text="Next",
            font=("Arial", 12, "bold"),
            bg="#3a6ea5", fg="white",
            relief="ridge", bd = 3, padx=10, pady=5,
            command=callback_next_page
        )
        next_btn.pack(side="left", padx=15)
       
        prev_btn.config(state="normal" if page > 0 else "disabled")
        next_btn.config(state="normal" if (page+1) * per_page < size else "disabled")