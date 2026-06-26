from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os
from flask import request
from ocr.ocr_module import extract_text
from database.db import create_database
from ml.predictor import predict_crime
from nlp.extractor import extract_information
from ml.severity import predict_severity
from ml.predictor import predict_crime
from database.fir_db import save_fir
from utils.pdf_generator import generate_report
import folium

app = Flask(__name__)
app.secret_key = "nexus_secret_key"

create_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect('crime_ai.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[4], password):
            return redirect(url_for('dashboard'))

        flash("Invalid Email or Password")
        return redirect(url_for('login'))

    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        full_name = request.form["full_name"]
        officer_id = request.form["officer_id"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        try:
            conn = sqlite3.connect('crime_ai.db')
            cursor = conn.cursor()

            cursor.execute('''
                INSERT INTO users
                (full_name, officer_id, email, password)
                VALUES (?, ?, ?, ?)
            ''', (full_name, officer_id, email, hashed_password))

            conn.commit()
            conn.close()

            flash("Account Created Successfully!")
            return redirect(url_for('login'))

        except:
            flash("Email or Officer ID already exists!")
            return redirect(url_for('signup'))

    return render_template("signup.html")


@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect('crime_ai.db')
    cursor = conn.cursor()

    # Total FIRs
    cursor.execute("SELECT COUNT(*) FROM firs")
    total_firs = cursor.fetchone()[0]

    # High Severity Cases
    cursor.execute(
        "SELECT COUNT(*) FROM firs WHERE severity='High' OR severity='Critical'"
    )
    high_cases = cursor.fetchone()[0]

    # Crime Distribution
    cursor.execute(
        "SELECT predicted_crime, COUNT(*) FROM firs GROUP BY predicted_crime"
    )

    crime_data = cursor.fetchall()

    conn.close()

    crimes = [row[0] for row in crime_data]
    counts = [row[1] for row in crime_data]

    return render_template(
        "dashboard.html",
        total_firs=total_firs,
        high_cases=high_cases,
        crimes=crimes,
        counts=counts
    )

@app.route("/upload_fir")
def upload_fir():
    return render_template("fir_upload.html")

@app.route("/process_fir", methods=["POST"])
def process_fir():

    file = request.files["fir_file"]

    if file:

        upload_folder = "static/uploads"
        os.makedirs(upload_folder, exist_ok=True)

        filepath = os.path.join(
            upload_folder,
            file.filename
        )

        file.save(filepath)

        # OCR
        extracted_text = extract_text(filepath)

        # Extract Information
        extracted_data = extract_information(extracted_text)

        # ML Prediction
        crime_prediction = predict_crime(extracted_text)
        extracted_data['predicted_crime'] = crime_prediction

        # Severity Prediction
        severity = predict_severity(crime_prediction)
        extracted_data['severity'] = severity

        # Generate PDF Report
        os.makedirs("static/reports", exist_ok=True)

        pdf_path = os.path.join(
            "static/reports",
            f"{extracted_data['fir_number']}.pdf"
        )

        generate_report(
            extracted_data,
            extracted_text,
            pdf_path
        )

        # Save FIR to Database
        save_fir(
            extracted_data,
            extracted_text,
            filepath
        )

        return render_template(
            "ocr_result.html",
            text=extracted_text,
            data=extracted_data,
            pdf_path=pdf_path
        )

    return "No file uploaded!"
@app.route("/cases")
def cases():

    conn = sqlite3.connect('crime_ai.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM firs")

    all_cases = cursor.fetchall()

    conn.close()

    return render_template(
        "cases.html",
        cases=all_cases
    )
@app.route("/crime_map")
def crime_map():

    conn = sqlite3.connect('crime_ai.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT location, predicted_crime, severity
        FROM firs
    """)

    cases = cursor.fetchall()

    conn.close()

    # Default center (India)
    crime_map = folium.Map(
        location=[20.5937, 78.9629],
        zoom_start=5
    )

    location_coordinates = {

        "Vijayawada": [16.5062, 80.6480],
        "Guntur": [16.3067, 80.4365],
        "Hyderabad": [17.3850, 78.4867],
        "Visakhapatnam": [17.6868, 83.2185],
        "Benz Circle, Vijayawada": [16.5068, 80.6489],
        "Mangalagiri": [16.4300, 80.5600]

    }

    for case in cases:

        location = case[0]
        crime = case[1]
        severity = case[2]

        if location in location_coordinates:

            lat, lon = location_coordinates[location]

            folium.Marker(
                [lat, lon],
                popup=f"""
                Crime: {crime}<br>
                Severity: {severity}
                """,
                tooltip=location
            ).add_to(crime_map)

    crime_map.save("templates/crime_map.html")

    return render_template("crime_map.html")

if __name__ == "__main__":
    app.run(debug=True)