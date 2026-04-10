import os
from flask import Flask
from .config import config


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    from .blueprints.web import web_bp
    from .blueprints.api import api_bp
    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp)

    from .errors import register_error_handlers
    register_error_handlers(app)

    return app


app = create_app()
