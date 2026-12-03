import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "expenses.db"

DEMO_CATEGORIES = [
    "Продукти", "Транспорт", "Навчання", "Розваги", "Здоров’я",
]
DEMO_EXPENSES = [
    ("Продукти в супермаркеті", 842.50, "2026-11-03", 1),
    ("Проїзний на місяць", 450.00, "2026-11-05", 2),
    ("Підручник з Python", 380.00, "2026-11-08", 3),
    ("Квитки в кіно", 260.00, "2026-11-12", 4),
    ("Вітаміни в аптеці", 195.80, "2026-11-14", 5),
    ("Овочі на ринку", 315.00, "2026-11-18", 1),
    ("Онлайн-курс з SQL", 990.00, "2026-11-20", 3),
    ("Таксі", 140.00, "2026-11-22", 2),
    ("Кава з друзями", 175.00, "2026-11-25", 4),
    ("Продукти на тиждень", 1120.40, "2026-11-29", 1),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.create_function("lower_uk", 1, lambda text: text.lower())
    return conn


def init_db():
    is_new = not DB_PATH.exists()
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            amount      REAL NOT NULL,
            spent_on    TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories (id)
        )
    """)
    if is_new:
        conn.executemany(
            "INSERT INTO categories (name) VALUES (?)",
            [(name,) for name in DEMO_CATEGORIES],
        )
        conn.executemany(
            "INSERT INTO expenses "
            "(title, amount, spent_on, category_id) "
            "VALUES (?, ?, ?, ?)",
            DEMO_EXPENSES,
        )
    conn.commit()
    conn.close()


def get_categories():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, name FROM categories ORDER BY name"
    ).fetchall()
    conn.close()
    return rows


def add_category(name):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO categories (name) VALUES (?)", (name,)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def delete_category(category_id):
    conn = get_connection()
    try:
        cur = conn.execute(
            "DELETE FROM categories WHERE id = ?", (category_id,)
        )
        conn.commit()
        return "deleted" if cur.rowcount else "not_found"
    except sqlite3.IntegrityError:
        return "in_use"
    finally:
        conn.close()


def add_expense(title, amount, spent_on, category_id):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO expenses "
            "(title, amount, spent_on, category_id) "
            "VALUES (?, ?, ?, ?)",
            (title, amount, spent_on, category_id),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_expenses(category_id=None, search=""):
    query = (
        "SELECT expenses.id, expenses.title, expenses.amount, "
        "expenses.spent_on, categories.name FROM expenses "
        "JOIN categories ON expenses.category_id = categories.id "
        "WHERE 1 = 1"
    )
    params = []
    if category_id is not None:
        query += " AND expenses.category_id = ?"
        params.append(category_id)
    if search:
        query += " AND lower_uk(expenses.title) LIKE ?"
        params.append("%" + search.lower() + "%")
    query += " ORDER BY expenses.spent_on DESC, expenses.id DESC"
    conn = get_connection()
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows


def update_expense_amount(expense_id, amount):
    conn = get_connection()
    cur = conn.execute(
        "UPDATE expenses SET amount = ? WHERE id = ?",
        (amount, expense_id),
    )
    conn.commit()
    changed = cur.rowcount
    conn.close()
    return changed


def delete_expense(expense_id):
    conn = get_connection()
    cur = conn.execute(
        "DELETE FROM expenses WHERE id = ?", (expense_id,)
    )
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    return deleted
