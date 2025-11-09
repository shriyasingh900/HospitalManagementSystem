# this is to Folder Route
# it iss to import all route blueprint\\\\\
from .auth_routes import auth_routes
from .admin_routes import admin_routes
from .doctor_routes import doctor_routes
from .patient_routes import patient_routes

__all__ = ['auth_routes', 'admin_routes', 'doctor_routes', 'patient_routes']


