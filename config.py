import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

# Make sure the instance folder exists before SQLite tries to use it
instance_path = os.path.join(basedir, 'instance')
os.makedirs(instance_path, exist_ok=True)


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key-change-me')

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(instance_path, 'todo.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False