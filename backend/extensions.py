# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask_login import LoginManager
# db = SQLAlchemy()
# migrate = Migrate()
# login_manager = LoginManager()
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask_jwt_extended import JWTManager
# from flask_cors import CORS
# db = SQLAlchemy()
# migrate = Migrate()
# jwt = JWTManager()
# cors = CORS()




# This is the central place to create extension instances so imports don't create circular references.

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

# You can adjust login options here:
login_manager.login_view = "auth.login"
