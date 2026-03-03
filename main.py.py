import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from services.auth_service import register_user, login_user
from services.finance_service import calculate_summary, add_transaction
from services.analytics_service import highest_spending_category
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class FinanceApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart Finance Manager")
        self.root.geometry("700x600")
        self.root.configure(bg="#1e1e1e")

        self.user_id = None
        self.show_login()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- LOGIN ----------------
    def show_login(self):
        self.clear_screen()

        tk.Label(self.root, text="Login", font=("Arial", 22),
                 bg="#1e1e1e", fg="white").pack(pady=20)

        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=10)

        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=10)

        tk.Button(self.root, text="Login",
                  command=self.login).pack(pady=10)

        tk.Button(self.root, text="Register",
                  command=self.show_register).pack()

    def show_register(self):
        self.clear_screen()

        tk.Label(self.root, text="Register", font=("Arial", 22),
                 bg="#1e1e1e", fg="white").pack(pady=20)

        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=10)

        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=10)

        tk.Button(self.root, text="Create Account",
                  command=self.register).pack(pady=10)

        tk.Button(self.root, text="Back to Login",
                  command=self.show_login).pack()

    def register(self):
        if register_user(self.username_entry.get(),
                         self.password_entry.get()):
            messagebox.showinfo("Success", "Account Created!")
            self.show_login()
        else:
            messagebox.showerror("Error", "Username exists!")

    def login(self):
        user = login_user(self.username_entry.get(),
                          self.password_entry.get())

        if user:
            self.user_id = user[0]
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    # ---------------- DASHBOARD ----------------
    def show_dashboard(self):
        self.clear_screen()

        tk.Label(self.root, text="Dashboard", font=("Arial", 24),
                 bg="#1e1e1e", fg="white").pack(pady=10)

        income, expense, savings = calculate_summary(self.user_id)

        tk.Label(self.root, text=f"Income: ₹{income}",
                 fg="green", bg="#1e1e1e").pack()

        tk.Label(self.root, text=f"Expense: ₹{expense}",
                 fg="red", bg="#1e1e1e").pack()

        tk.Label(self.root, text=f"Savings: ₹{savings}",
                 fg="cyan", bg="#1e1e1e").pack()

        tk.Button(self.root, text="Add Transaction",
                  command=self.show_add_transaction).pack(pady=10)

        tk.Button(self.root, text="Refresh",
                  command=self.show_dashboard).pack(pady=5)

        tk.Button(self.root, text="Logout",
                  command=self.show_login).pack(pady=5)

        self.show_chart(expense)

        self.show_insight()

    # ---------------- ADD TRANSACTION ----------------
    def show_add_transaction(self):
        self.clear_screen()

        tk.Label(self.root, text="Add Transaction",
                 font=("Arial", 20),
                 bg="#1e1e1e", fg="white").pack(pady=20)

        self.type_var = tk.StringVar()
        ttk.Combobox(self.root,
                     textvariable=self.type_var,
                     values=["income", "expense"]).pack(pady=5)

        self.category_entry = tk.Entry(self.root)
        self.category_entry.insert(0, "Category")
        self.category_entry.pack(pady=5)

        self.amount_entry = tk.Entry(self.root)
        self.amount_entry.insert(0, "Amount")
        self.amount_entry.pack(pady=5)

        tk.Button(self.root, text="Save",
                  command=self.save_transaction).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.show_dashboard).pack()

    def save_transaction(self):
        t_type = self.type_var.get()
        category = self.category_entry.get()
        amount = float(self.amount_entry.get())
        date = datetime.now().strftime("%Y-%m-%d")

        add_transaction(self.user_id,
                        t_type,
                        category,
                        amount,
                        date)

        messagebox.showinfo("Success", "Transaction Added!")
        self.show_dashboard()

    # ---------------- PIE CHART ----------------
    def show_chart(self, expense):
        if expense == 0:
            return

        fig, ax = plt.subplots()
        ax.pie([expense], labels=["Expenses"], autopct="%1.1f%%")

        canvas = FigureCanvasTkAgg(fig, master=self.root)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

    # ---------------- ANALYTICS ----------------
    def show_insight(self):
        result = highest_spending_category(self.user_id)

        if result:
            category, total = result
            tk.Label(self.root,
                     text=f"Top Spending: {category} (₹{total})",
                     fg="orange",
                     bg="#1e1e1e").pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()
