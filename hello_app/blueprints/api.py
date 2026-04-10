from flask import Blueprint, current_app

api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/data')
def get_data():
    return current_app.send_static_file('data.json')
