# Hospital-Management-System
Application to manage patients, doctors, appointments, and treatments. This project is a Flask-based project. It provides APIs for Admin, Doctor, and Patient roles.
Hospital Management System (HMS) web application that allows Admins, Doctors, and Patients to interact with the system based on their roles.

Frameworks on which the project is built:
1) Flask for application back-end
2) Jinja2 templating, HTML, CSS and Bootstraps for application front-end
3) SQLite for database (No other database is permitted)


Setup (Windows PowerShell):
1. cd backend
2. python -m venv .venv
3. .venv\Scripts\Activate.ps1
4. pip install -r requirements.txt
5. python app.py




# Below steps are not required as per the new changes until the end of the line.
Setup (Windows PowerShell):
1. python -m venv .venv
2. .venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. set FLASK_APP=run.py (or use $env:FLASK_APP in PowerShell)
5. flask --app run db init
6. flask --app run db migrate -m "initial"
7. flask --app run db upgrade
8. python run.py


File Run

1) Virtual Environment- & C:/Users/shriy/Downloads/Hospital-Management-System/.venv/Scripts/Activate.ps1

2) Requirements- pip install -r requirements.txt

3) Set Flask environment variables- $env:FLASK_APP = "run.py"
    				    $env:FLASK_DEBUG = "1"

4) Initialize the database- flask db init
   			    flask db migrate -m "initial models"
   			    flask db upgrade

5) Create an admin use- python -m backend.create_admin

6) Run the backend server- python run.py

7) flask run- To run the flask backend

8) You should see:  * Serving Flask app 'backend.app'
 		    * Debug mode: on
 		    * Running on http://127.0.0.1:5000

9) Run Frontend- npm run dev
