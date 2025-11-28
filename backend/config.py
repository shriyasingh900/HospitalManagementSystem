# import os
# from pathlib import Path
# BASE_DIR = Path(__file__).resolve().parent
# class Config:
# SECRET_EY = os.environ.get('SECRET_KEY', 'dev-secret')
# SQLALCHEMY_DATABASE_URI= os.environ.get('DATAASE_URL') or f'sqlite:///{BSE_DIR / "app.db"}'
# SQLALCHEMY_TRACK_MODFICATIONS = False
# import os
# from pathlib mport Path
# from dotenv import load_dotenv
# # Load .env if present
# BASE_DIR = Path(__fle__).resolve().parent
# env_path = BASE_DIR / '.env'
# if env_ath.exists():
#  load_dotenv(env_path)
# class Config:
# SECRET_KEY = osenviron.get('SECRET_KEY', 'dev-secret-change-me')
#   SQLALCHEMY_DATABASE_URI = os.enviro.get('DATABASE_URL') or f"sqlite:///{BASE_DIR / 'app.db'}"
#  SQLALCHEMY_TRACK_MODIFICATIONS = False
#  JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', os.environ.get('SECRET_KEY', 'hospital'))
#  PROPAGATE_EXCEPTIONS = True
# this is my hospital management system project with simplified code to understand betterly

# // Handles talking to the databases, the connection stuff.
# // to makes sure we can actualy conect before try to do anything else
# // Got the URL and pasword hiden away in here



# This is to simple confiiguration filee. 

import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hospital-management-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

# Load .env if its presentt

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}