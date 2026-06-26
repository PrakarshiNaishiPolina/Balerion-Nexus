import sqlite3

def create_database():
    conn = sqlite3.connect('crime_ai.db')

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            officer_id TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    cursor.execute('''
CREATE TABLE IF NOT EXISTS firs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fir_number TEXT,
    victim_name TEXT,
    accused_name TEXT,
    incident_date TEXT,
    location TEXT,
    crime_type TEXT,
    predicted_crime TEXT,
    severity TEXT,
    extracted_text TEXT,
    file_path TEXT
)
''')

    conn.commit()
    conn.close()

create_database()