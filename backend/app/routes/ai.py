from flask import Blueprint, request, jsonify

from app.services.ai_service import (
    get_adaptive_learning_recommendation
)

ai_bp = Blueprint("ai", __name__)


@ai_bp.route("/api/ai/adaptive-learning", methods=["POST"])
def adaptive_learning_recommendation():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Please provide valid JSON data."
        }), 400

    required_fields = [
        "correct_answers",
        "total_attempts",
        "current_difficulty",
        "completion_rate"
    ]

    if not all(field in data for field in required_fields):
        return jsonify({
            "success": False,
            "message": "Missing required fields."
        }), 400

    try:
        result = get_adaptive_learning_recommendation(
            correct_answers=data["correct_answers"],
            total_attempts=data["total_attempts"],
            current_difficulty=data["current_difficulty"],
            completion_rate=data["completion_rate"]
        )

        return jsonify({
            "success": True,
            "recommendation": result
        }), 200

    except (ValueError, TypeError, AttributeError) as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 400