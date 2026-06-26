import sqlite3

def save_fir(data, text, filepath):

    conn = sqlite3.connect('crime_ai.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO firs(
            fir_number,
            victim_name,
            accused_name,
            incident_date,
            location,
            crime_type,
            predicted_crime,
            severity,
            extracted_text,
            file_path
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (

        data['fir_number'],
        data['victim_name'],
        data['accused_name'],
        data['date'],
        data['location'],
        data['crime_type'],
        data['predicted_crime'],
        data['severity'],
        text,
        filepath

    ))

    conn.commit()
    conn.close()