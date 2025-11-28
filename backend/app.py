# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flsk_migrate import Migrate
# from flask_cors import CORS
# from config import Config 
# db = SQLAlchemy()
# migrate = Migrate()
# def rate_ap(config_class=Config):
# 	app = Flask(__name__)
# app.onfig.from_object(config_class)
# db.ini_app(app)
# 	migrate.init_app(app, db)
#CORS(app)
#rom backndroutes import api_bp
# 	app.register_blueprint(api_bp, url_prefix='/api')
# 	return a
# from flask import Flask
# from flask_cors import COR
# from config import Config
# from extnsions import db, migrate, login_manager
# def creat_app(config_class=Config):
#   app = Flask(__name__)
#     app.config.from_object(config_class)
#  # initialze extensions
#  db.initapp(app)
#   migrte.init_app(app, db)
#   login_manager.init_app(app)
#  CORS(app)
#   # register blueprints
#   from routes.routes import api_bp
#   from routes.auth_routes import auth_bp
#  app.register_blueprint(api_bp, url_prefix='/api')
#   app.rgister_blueprint(auth_bp, url_prefix='/auth')
#   return app
# from flask import Flask
# from config import Config
# from extenions import db, migrate, jwt, cors
# def create_app(config_class=Config):
#     app = Flask(__name__)
#     app.config.from_object(config_class)
#  # Initialize extensions
#   db.init_app(app)
#   migrate.init_app(app, db)
#   jwt.init_pp(app)
#   cors.init_app(app, resources={r"/api/*": {"origins": "*"}})
# # import blueprints and register
#  from auth_routes import auth_bp
#  from admin_routes import admin_bp
#  from doctor_routes import doctor_bp
#  from patien_routes import patient_bp
#  from appointment_routes import appointment_bp
#  app.register_blueprint(auth_bp, url_prefix='/api/auth')
#  app.register_blueprint(admin_bp, url_prefix='/api/admin')
#  app.register_blueprint(doctor_bp, url_prefix='/api/doctor')
#  app.registe_blueprint(patient_bp, url_prefix='/api/patient')
#   app.register_blueprint(appointment_bp, url_prefix='/api/appointments')
#    # simple health route
#   @app.route('/')
#   def index():
#    return {"message": "Hospital Management API running"}
# this is my hospital management system backend app.py file with simple code file for better understand


# // This file is the starting point of our backend part section to sets up the aplication, connect to database, and configure
# // The server is initialized here and listens for incoming req the specify ports



# This is to main aplication file where the Flask app is create, configure, and run.

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from datetime import datetime, timedelta
import os

# this is for import extensions
from extensions import db, bcrypt, jwt

app = Flask(__name__)
CORS(app)

# this is for Configration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'hospitalmanagementsyatem'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

# Initializeing thr extension with app
db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)

# ========----------============ FRONTEND ROUTE ===========++++++++++++++++=========

@app.route('/')
def index():
    """Home pages - redirects to apropriate dashbaord or loginn"""
    return render_template('base.html')

@app.route('/login')
def loginPage():
    """Login pages"""
    return render_template('auth/login.html')

@app.route('/register')
def registerPage():
    """Registration pages"""
    return render_template('auth/register.html')

# Admin Routes
@app.route('/admin/dashboard')
def adminDashboardPage():
    """Admin dashboard pages"""
    return render_template('admin/dashboard.html')

@app.route('/admin/manage_doctors')
def adminManagedoctorsPage():
    """Admin manage doctors pages"""
    return render_template('admin/manage_doctors.html')

@app.route('/admin/manage_patients')
def adminManagePatientspage():
    """Admin manage patients pages"""
    return render_template('admin/manage_patients.html')

@app.route('/admin/appointments')
def adminAppointmentsPage():
    """Admin apointments pages"""
    return render_template('admin/appointments.html')

# this is to Doctor Route
@app.route('/doctor/dashboard')
def doctorDashboardPage():
    """Doctor dashboard pages"""
    return render_template('doctor/dashboard.html')

@app.route('/doctor/appointments')
def doctorAppointmentsPage():
    """Doctor apointments pages"""
    return render_template('doctor/appointments.html')

@app.route('/doctor/patient_history')
def doctorPatientHistoryPage():
    """Doctor pateint history pages"""
    return render_template('doctor/patient_history.html')

# this is to Patient Route
@app.route('/patient/dashboard')
def patientDashboardPage():
    """Pateint dashboard pages"""
    return render_template('patient/dashboard.html')

@app.route('/patient/book_appointment')
def patientBookAppointmentPage():
    """Pateint book apointment pages"""
    return render_template('patient/book_appointment.html')

@app.route('/patient/history')
def patientHistoryPage():
    """Patient history pages"""
    return render_template('patient/history.html')

# ========-------============ API HEALTH CHECKing =======---------=============

@app.route('/api/health')
def health_check():
    """Health checking endpoint"""
    return jsonify({
        "status": "healthy", 
        "timestamp": datetime.utcnow().isoformat(),
        "message": "Hospital Management System API is running"
    })

# ===========------========= ERRORs HANDLERS =======---------=============

@app.errorhandler(404)
def not_found(error):
    """Handleing 404 errors"""
    if request.path.startswith('/api/'):
        return jsonify({"error": "API endpoint not found"}), 404
    return render_template('base.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handleing 500 errors"""
    if request.path.startswith('/api/'):
        return jsonify({"error": "Internal server error"}), 500
    return render_template('base.html'), 500

@app.errorhandler(401)
def unauthorized(error):
    """Handleing 401 errors"""
    if request.path.startswith('/api/'):
        return jsonify({"error": "Unauthorized access"}), 401
    return render_template('auth/login.html'), 401

# =========+++++++++============ INITIALIZATIONs =======----------==--===========

def register_blueprints():
    """Registering all API blueprint"""
    try:
        from routes.auth_routes import auth_routes
        from routes.admin_routes import admin_routes
        from routes.doctor_routes import doctor_routes
        from routes.patient_routes import patient_routes
        
        app.register_blueprint(auth_routes, url_prefix='/api/auth')
        app.register_blueprint(admin_routes, url_prefix='/api/admin')
        app.register_blueprint(doctor_routes, url_prefix='/api/doctor')
        app.register_blueprint(patient_routes, url_prefix='/api/patient')
        print("All blueprints registered successful")
    except ImportError as e:
        print(f"Error import blueprint: {e}")
        raise

def create_default_admin():
    """for Create default admin user if none exists"""
    from models import User
    
    try:
        with app.app_context():
            admin_exists = User.query.filter_by(role='admin').first()
            if not admin_exists:
                admin_user = User(
                    username='admin',
                    email='admin@hospital.com',
                    role='admin'
                )
                admin_user.set_password('admin123')
                db.session.add(admin_user)
                db.session.commit()
                print("Default admin user create: admin@hospital.com / admin123")
            else:
                print("Admin user already exist")
    except Exception as e:
        print(f"Error create default admin: {e}")

if __name__ == '__main__':
    # for Register blueprints
    register_blueprints()
    
    with app.app_context():
        # for Create all database tables
        db.create_all()
        # for Create default admin user
        create_default_admin()
    
    print("Hospital Management System starting...")
    print("Available routes:")
    print("  Frontend:")
    print("  - Home: http://localhost:5000/")
    print("  - Login: http://localhost:5000/login")
    print("  - Register: http://localhost:5000/register")
    print("  - Admin Dashboard: http://localhost:5000/admin/dashboard")
    print("  - Doctor Dashboard: http://localhost:5000/doctor/dashboard")
    print("  - Patient Dashboard: http://localhost:5000/patient/dashboard")
    print("  API:")
    print("  - Health Check: http://localhost:5000/api/health")
    print("  - API Base: http://localhost:5000/api/")
    
    app.run(debug=True, port=5000)