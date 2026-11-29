from flask import Blueprint, request, jsonify

progress_bp = Blueprint(
    "progress",
    __name__,
    url_prefix="/api/progress"
)


@progress_bp.route("/<student_id>", methods=["GET"])
def get_progress(student_id):

    return jsonify({
        "success": True,
        "student_id": student_id,
        "progress": [],
        "message": "Progress retrieved successfully"
    }), 200


@progress_bp.route("", methods=["POST"])
def save_progress():

    data = request.get_json(silent=True) or {}

    if not data:
        return jsonify({
            "success": False,
            "message": "Progress data is required"
        }), 400

    return jsonify({
        "success": True,
        "message": "Progress received successfully"
    }), 200