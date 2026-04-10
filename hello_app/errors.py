from flask import render_template_string


def register_error_handlers(app):

    @app.errorhandler(404)
    def not_found_error(error):
        return render_template_string('<!DOCTYPE html><html><head><title>404 Not Found</title></head><body><h1>Not Found</h1><p>The requested URL was not found on the server.</p></body></html>'), 404

    @app.errorhandler(500)
    def internal_error(error):
        return render_template_string('<!DOCTYPE html><html><head><title>500 Internal Server Error</title></head><body><h1>Internal Server Error</h1><p>The server encountered an internal error and was unable to complete your request.</p></body></html>'), 500
