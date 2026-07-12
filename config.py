import os
from dotenv import load_dotenv

# Find the folder this file lives in, and load the .env file from there
basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))


class Config:
    # Used by Flask to sign session cookies securely
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key-change-me')

    # Where the SQLite database file lives
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(basedir, 'instance', 'todo.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False