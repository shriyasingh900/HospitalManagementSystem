# Hospital-Management-System
Application to manage patients, doctors, appointments, and treatments. This project is a Flask-based project. It provides APIs for Admin, Doctor, and Patient roles.
Hospital Management System (HMS) web application that allows Admins, Doctors, and Patients to interact with the system based on their roles.

Frameworks on which the project is built:
1) Flask for application back-end
2) Jinja2 templating, HTML, CSS and Bootstraps for application front-end
3) SQLite for database (No other database is permitted)


Setup (Windows PowerShell):
1. python -m venv .venv
2. .venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. set FLASK_APP=run.py (or use $env:FLASK_APP in PowerShell)
5. flask --app run db init
6. flask --app run db migrate -m "initial"
7. flask --app run db upgrade
8. python run.py

Notes:
- The design uses Users (roles), Doctor/Patient profiles, Appointments, Treatments, and Availability.
- I implemented conflict prevention by checking exact time slots and availability.
