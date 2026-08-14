import sqlite3


DATABASE = "resumes.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            skills TEXT,
            education TEXT,
            raw_text TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_resume(data):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO resumes
        (name, email, phone, skills, education, raw_text)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["name"],
        data["email"],
        data["phone"],
        ", ".join(data["skills"]),
        ", ".join(data["education"]),
        data["raw_text"]
    ))

    connection.commit()
    connection.close()


def get_all_resumes():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email, phone, skills, education
        FROM resumes
        ORDER BY id DESC
    """)

    resumes = cursor.fetchall()

    connection.close()

    return resumes 
