from flask import Blueprint, current_app

api_bp = Blueprint('api', __name__)

@api_bp.route("/api/data")
def get_data():
    return current_app.send_static_file("data.json")