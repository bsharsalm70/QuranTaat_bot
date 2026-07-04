import sqlite3

# الاتصال بقاعدة البيانات
conn = sqlite3.connect("dhikr.db", check_same_thread=False)
cursor = conn.cursor()


def create_tables():

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            telegram_id INTEGER PRIMARY KEY,
            first_name TEXT,
            username TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dhikr_counts (
            telegram_id INTEGER,
            dhikr_key TEXT,
            count INTEGER DEFAULT 0,
            PRIMARY KEY (telegram_id, dhikr_key)
        )
    """)

    conn.commit()


def add_user(telegram_id, first_name, username):

    cursor.execute("""
        INSERT OR IGNORE INTO users
        (telegram_id, first_name, username)
        VALUES (?, ?, ?)
    """, (telegram_id, first_name, username))

    conn.commit()


def increase_dhikr(telegram_id, dhikr_key):

    cursor.execute("""
        INSERT OR IGNORE INTO dhikr_counts
        (telegram_id, dhikr_key, count)
        VALUES (?, ?, 0)
    """, (telegram_id, dhikr_key))

    cursor.execute("""
        UPDATE dhikr_counts
        SET count = count + 1
        WHERE telegram_id = ? AND dhikr_key = ?
    """, (telegram_id, dhikr_key))

    conn.commit()


def get_dhikr_count(telegram_id, dhikr_key):

    cursor.execute("""
        SELECT count
        FROM dhikr_counts
        WHERE telegram_id = ? AND dhikr_key = ?
    """, (telegram_id, dhikr_key))

    result = cursor.fetchone()

    if result:
        return result[0]

    return 0


def get_all_counts(telegram_id):

    cursor.execute("""
        SELECT dhikr_key, count
        FROM dhikr_counts
        WHERE telegram_id = ?
    """, (telegram_id,))

    return cursor.fetchall()