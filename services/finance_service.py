from utils.db import get_connection


def add_transaction(user_id, t_type, category, amount, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (user_id, type, category, amount, date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, t_type, category, amount, date))

    conn.commit()
    conn.close()


def get_user_transactions(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT type, category, amount, date
        FROM transactions
        WHERE user_id = ?
    """, (user_id,))

    transactions = cursor.fetchall()
    conn.close()

    return transactions


def calculate_summary(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT type, SUM(amount)
        FROM transactions
        WHERE user_id = ?
        GROUP BY type
    """, (user_id,))

    results = cursor.fetchall()
    conn.close()

    income = 0
    expense = 0

    for row in results:
        if row[0] == "income":
            income = row[1]
        elif row[0] == "expense":
            expense = row[1]

    savings = income - expense

    return income, expense, savings