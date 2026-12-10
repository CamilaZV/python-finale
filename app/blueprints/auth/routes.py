from flask import render_template, redirect, url_for, abort
from app.blueprints.auth import bp

@bp.route("/login")
def login():
    return "Login"