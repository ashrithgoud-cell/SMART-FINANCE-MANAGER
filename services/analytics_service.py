from utils.db import get_connection
from datetime import datetime


def highest_spending_category(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount) as total
        FROM transactions
        WHERE user_id = ? AND type = 'expense'
        GROUP BY category
        ORDER BY total DESC
        LIMIT 1
    """, (user_id,))

    result = cursor.fetchone()
    conn.close()

    return result


def monthly_comparison(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    current_month = datetime.now().strftime("%Y-%m")
    last_month = datetime.now().replace(month=datetime.now().month - 1).strftime("%Y-%m")

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id = ? AND type = 'expense' AND date LIKE ?
    """, (user_id, f"{current_month}%"))

    current_total = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id = ? AND type = 'expense' AND date LIKE ?
    """, (user_id, f"{last_month}%"))

    last_total = cursor.fetchone()[0] or 0

    conn.close()

    if last_total == 0:
        return current_total, last_total, 0

    percentage_change = ((current_total - last_total) / last_total) * 100

    return current_total, last_total, round(percentage_change, 2)