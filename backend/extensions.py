# from flask_sqlalchemy import SQLAlchemy
# from flsk_migrate import Migrate
# from flask_logn import LoginManager
# db = SQAlchemy()
# migrate = Migrate()
# login_manager = LoginManager()
# from flsk_sqlalchemy import SQLAlchemy
# from flak_migrate import Migrate
# from flask_jwt_extended iport JWTManager
# from flak_ors import CORS
# db = SQLAlchmy()
# migrte = Migrate()
# jwt = JWTmanager()
# cors = CORS()

# This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.



# This is the central place to create extension instances so imports don't create circular references.
# this is to extension like databse and bcrypt and jwt

from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()