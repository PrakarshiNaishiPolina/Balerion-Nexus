🕵️ Crime Information Extraction & Analysis System 🚔

Welcome to the Crime Information Extraction & Analysis System, an intelligent web-based application that automates the extraction and analysis of information from crime reports and related documents. By leveraging the power of Optical Character Recognition (OCR) and Natural Language Processing (NLP), the system transforms unstructured crime documents into meaningful, structured information for easier investigation and analysis.

💡 About the Project

The Crime Information Extraction & Analysis System is a full-stack web application developed to assist law enforcement agencies, investigators, and analysts in processing crime-related documents efficiently.

Traditionally, extracting information from FIRs, witness statements, or crime reports is a manual and time-consuming task. This project automates the process by extracting text from uploaded documents/images and identifying crucial entities such as crime type, victim details, accused details, locations, dates, and severity levels.

The system aims to reduce manual effort, improve accuracy, and enable faster crime analysis through intelligent document processing.

🔧 Tech Stack
🖥️ Frontend
HTML5 – Structure and content of web pages
CSS3 – Styling and responsive design
Bootstrap – Responsive UI components and layouts
JavaScript – Interactive client-side functionality
Jinja2 – Dynamic template rendering with Flask
🧠 Backend
Python
Flask – Web framework for backend development
OCR (Tesseract OCR) – Text extraction from images/documents
Natural Language Processing (spaCy/NLTK) – Information extraction and text analysis
🗃️ Database
SQLite – Lightweight database for storing extracted crime records
📚 Additional Libraries
OpenCV – Image preprocessing for improved OCR accuracy
Pandas – Data manipulation and analysis
Matplotlib – Data visualization and crime statistics
NumPy – Numerical computations
🛠️ Additional Tools
Git & GitHub – Version control and collaboration
VS Code – Development environment
✨ Features

📄 Document Upload – Upload crime reports, FIRs, or scanned documents.

🔍 OCR-Based Text Extraction – Extract textual information from uploaded images and scanned documents automatically.

🧠 Named Entity Recognition (NER) – Identify and extract important entities such as:

Victim Name
Accused Name
Crime Type
Location
Date and Time
Weapons Involved

⚠️ Crime Severity Analysis – Predict and classify the severity level of the crime based on extracted information.

📊 Crime Analytics Dashboard – Visualize crime statistics and trends using graphs and charts.

💾 Data Storage – Store extracted records securely for future reference and analysis.

🎨 User-Friendly Interface – Clean, intuitive, and responsive web interface.

📱 Responsive Design – Accessible across desktops, tablets, and mobile devices.

🚀 How It Works
Upload a crime-related document or image.
The system preprocesses the image for better readability.
OCR extracts text from the uploaded document.
NLP techniques analyze the extracted text.
Important entities and crime details are identified and structured.
The system predicts the severity level of the crime.
Results are displayed to the user along with analytical insights.
