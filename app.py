import tkinter as tk
from UI_auth import Auth

def main():
    root = tk.Tk()
    root.title("Quiz App")
    root.state("zoomed")
    root.config(bg="white")
    
    Auth(root)

    root.mainloop()

if __name__ == "__main__":
    main()
