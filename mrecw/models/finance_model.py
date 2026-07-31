from .database import get_db_connection

def save_finance(user_id, income, expenses, savings):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO finance (user_id, income, expenses, savings) VALUES (?, ?, ?, ?)",
        (user_id, income, expenses, savings)
    )
    conn.commit()
    conn.close()
