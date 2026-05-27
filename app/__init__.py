import os
from flask import Flask
from dotenv import load_dotenv
from .db import init_db


def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-robotica-casa-autonoma')
    init_db()
    from .routes import bp
    app.register_blueprint(bp)
    return app
