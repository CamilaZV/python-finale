from flask import render_template, redirect, url_for, abort
from app.blueprints.main import bp

@bp.route("/")
def index():
    return render_template("index.html")