from datetime import datetime
from flask import render_template
from . import web_bp


@web_bp.route("/")
def home():
    return render_template("home.html")


@web_bp.route("/about/")
def about():
    return render_template("about.html")


@web_bp.route("/contact/")
def contact():
    return render_template("contact.html")


@web_bp.route("/hello/")
@web_bp.route("/hello/<name>")
def hello_there(name=None):
    return render_template(
        "hello_there.html",
        name=name,
        date=datetime.now()
    )
