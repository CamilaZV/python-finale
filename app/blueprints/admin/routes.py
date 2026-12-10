from flask import render_template, redirect, url_for, abort
from app.blueprints.admin import bp

@bp.route("/")
def dashboard():
    return "Admin"

