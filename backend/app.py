# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask_cors import CORS
# from config import Config 
# db = SQLAlchemy()
# migrate = Migrate()
# def rate_app(config_class=Config):
# 	app = Flask(__name__)
# app.onfig.from_object(config_class)
# db.init_app(app)
# 	migrate.init_app(app, db)
#CORS(app)
#rom backendroutes import api_bp
# 	app.register_blueprint(api_bp, url_prefix='/api')
# 	return a
# from flask import Flask
# from flask_cors import COR
# from config import Config
# from extnsions import db, migrate, login_manager
# def create_app(config_class=Config):
#   app = Flask(__name__)
#     app.config.from_object(config_class)
#  # initialze extensions
#  db.init_app(app)
#   migrte.init_app(app, db)
#   login_manager.init_app(app)
#  CORS(app)
#   # register blueprints
#   from routes.routes import api_bp
#   from routes.auth_routes import auth_bp
#  app.register_blueprint(api_bp, url_prefix='/api')
#   app.register_blueprint(auth_bp, url_prefix='/auth')
#   return app
# from flask import Flask
# from config import Config
# from extensions import db, migrate, jwt, cors
# def create_app(config_class=Config):
#     app = Flask(__name__)
#     app.config.from_object(config_class)
#  # Initialize extensions
#   db.init_app(app)
#   migrate.init_app(app, db)
#   jwt.init_app(app)
#   cors.init_app(app, resources={r"/api/*": {"origins": "*"}})
# # import blueprints and register
#  from auth_routes import auth_bp
#  from admin_routes import admin_bp
#  from doctor_routes import doctor_bp
#  from patient_routes import patient_bp
#  from appointment_routes import appointment_bp
#  app.register_blueprint(auth_bp, url_prefix='/api/auth')
#  app.register_blueprint(admin_bp, url_prefix='/api/admin')
#  app.register_blueprint(doctor_bp, url_prefix='/api/doctor')
#  app.register_blueprint(patient_bp, url_prefix='/api/patient')
#   app.register_blueprint(appointment_bp, url_prefix='/api/appointments')
#    # simple health route
#   @app.route('/')
#   def index():
#    return {"message": "Hospital Management API running"}




from flask import Flask
from flask_migrate import Migrate
from flask_login import LoginManager
from .config import Config
from .extensions import db, migrate, login_manager
from .models import User
from .routes import register_routes 

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize the extensions
    db.init_app(app)
    migrate = Migrate(app, db)
    login_manager = LoginManager(app)
    login_manager.login_view = "auth.login"

    # Register all the route blueprints
    register_routes(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app
