
from flask import Blueprint, request, jsonify

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    if not all([name, email, password, role]):
        return jsonify({
            "success": False,
            "message": "All fields are required"
        }), 400

    if role not in ["student", "caregiver", "teacher"]:
        return jsonify({
            "success": False,
            "message": "Invalid user role"
        }), 400

    return jsonify({
        "success": True,
        "message": "Registration request validated",
        "user": {
            "name": name,
            "email": email,
            "role": role
        }
    }), 200

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    return jsonify({
        "success": True,
        "message": "Login request received",
        "note": "Database authentication will be implemented after PostgreSQL integration"
    }), 200
