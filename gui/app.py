import tkinter as tk
from tkinter import messagebox
from services.auth_service import register_user, login_user


class FinanceApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart Finance Manager")
        self.root.geometry("400x400")
        self.root.configure(bg="#1e1e1e")

        self.show_login()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_screen()

        tk.Label(self.root, text="Login", font=("Arial", 18), bg="#1e1e1e", fg="white").pack(pady=20)

        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=10)

        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=10)

        tk.Button(self.root, text="Login", command=self.login).pack(pady=10)
        tk.Button(self.root, text="Go to Register", command=self.show_register).pack()

    def show_register(self):
        self.clear_screen()

        tk.Label(self.root, text="Register", font=("Arial", 18), bg="#1e1e1e", fg="white").pack(pady=20)

        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=10)

        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=10)

        tk.Button(self.root, text="Register", command=self.register).pack(pady=10)
        tk.Button(self.root, text="Go to Login", command=self.show_login).pack()

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if register_user(username, password):
            messagebox.showinfo("Success", "Registered Successfully!")
            self.show_login()
        else:
            messagebox.showerror("Error", "Username already exists!")

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        user = login_user(username, password)

        if user:
            messagebox.showinfo("Success", "Login Successful!")
        else:
            messagebox.showerror("Error", "Invalid Credentials")


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()