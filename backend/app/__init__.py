
from flask import Flask, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

from app.routes.auth import auth_bp
from app.routes.ai import ai_bp
from app.database import db



def create_app():
    from pathlib import Path

    BASE_DIR = Path(__file__).resolve().parent.parent
    load_dotenv(BASE_DIR / ".env")

    app = Flask(__name__)

    # Database configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize extensions
    CORS(app)
    db.init_app(app)

    # Register routes
    app.register_blueprint(auth_bp)
    app.register_blueprint(ai_bp)

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Welcome to AbilityLearn AI!",
            "status": "Backend is running"
        }), 200

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({
            "success": True,
            "message": "AbilityLearn AI API is working!"
        }), 200

    return app
