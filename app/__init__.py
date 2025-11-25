from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.database import db
from app.controllers import api

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # ⬅️ APENAS flask-cors, SEM middleware manual
    CORS(app, 
         origins=["http://localhost:5173", "http://127.0.0.1:5173"],
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
         allow_headers=["Content-Type", "Authorization", "X-Requested-With"],
         supports_credentials=True)
    
    db.init_app(app)

    with app.app_context():
        db.create_all()

    api.init_app(app)
    
    return app