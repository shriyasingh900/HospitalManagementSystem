# import os
# from pathlib import Path
# BASE_DIR = Path(__file__).resolve().parent
# class Config:
# SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret')
# SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f'sqlite:///{BASE_DIR / "app.db"}'
# SQLALCHEMY_TRACK_MODIFICATIONS = False
# import os
# from pathlib import Path
# from dotenv import load_dotenv
# # Load .env if present
# BASE_DIR = Path(__file__).resolve().parent
# env_path = BASE_DIR / '.env'
# if env_path.exists():
#  load_dotenv(env_path)
# class Config:
# SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-change-me')
#   SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f"sqlite:///{BASE_DIR / 'app.db'}"
#  SQLALCHEMY_TRACK_MODIFICATIONS = False
#  JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', os.environ.get('SECRET_KEY', 'jwt-secret-change-me'))
#  PROPAGATE_EXCEPTIONS = True




# This is the simple configuration file. 
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env if present
BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / '.env'
if env_path.exists():
    load_dotenv(env_path)

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-change-me')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f"sqlite:///{BASE_DIR / 'app.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', os.environ.get('SECRET_KEY', 'jwt-secret-change-me'))
    PROPAGATE_EXCEPTIONS = True


