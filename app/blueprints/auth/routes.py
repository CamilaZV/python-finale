from flask import render_template, redirect, url_for, flash
from werkzeug.security import generate_password_hash

from app.blueprints.auth import bp
from app.blueprints.auth.forms import RegistrationForm

from app.extensions import db
from app.models import Role, User, Profile


@bp.route("/register", methods=["GET", "POST"])
def register():
    # prende i dati del form 
    form = RegistrationForm()

    # Questo if è True solo se la richiesta POST, il token CSRF e tutti validatori passano
    if form.validate_on_submit():
        # va alla tabella role e cerca user(ci sonno solo user e admin) per asegnarlo al utente che si sta registrando
        role = db.session.scalar(db.select(Role).where(Role.name == "user"))

        user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=generate_password_hash(form.password.data),
            role=role
        )
        user.profile = Profile() # profilo collegato vuoto, SQLAlchemy compila da solo profiles.user_id al commit

        db.session.add(user)
        db.session.commit()

        flash("Registrazione completata. Ora puoi accedere.", "success")
        return redirect(url_for("auth.login"))

    if form.errors:
        flash("Controlla i campi evidenziati.", "danger")

    return render_template("register.html", form=form)

@bp.route("/login")
def login():
    return "Login"