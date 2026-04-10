import os
from flask import Flask, render_template
from .config import config_by_name
from .blueprints.web import web_bp
from .blueprints.api import api_bp

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')
    
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    app.register_blueprint(web_bp, name='')
    app.register_blueprint(api_bp, name='api')

    @app.errorhandler(404)
    def not_found(error):
        return render_template('home.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        return render_template('home.html'), 500

    return app

app = create_app()