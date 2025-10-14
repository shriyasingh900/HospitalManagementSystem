# from .routes import api_bp
# from .auth_routes import auth_bp

# __all__ = ['api_bp', 'auth_bp']


from .auth_routes import auth_bp
from .admin_routes import admin_bp
from .doctor_routes import doctor_bp
from .patient_routes import patient_bp
from .appointment_routes import appointment_bp


def register_routes(app):
    #Registering all the  blueprints within the main Flask app...
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(doctor_bp, url_prefix="/api/doctor")
    app.register_blueprint(patient_bp, url_prefix="/api/patient")
    app.register_blueprint(appointment_bp, url_prefix="/api/appointments")


