from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, Email, EqualTo, Regexp, ValidationError

from app.extensions import db
from app.models import User

SAFE_SYMBOLS = "!@#$%^&*()-_=+[]{}.,:?"
FORBIDDEN_IN_PASSWORD = ("'", '"', ";", "--")

def normalize(value):
    """Strip and lowercase strings. Used only on username and email."""    
    if isinstance(value, str):
        return value.strip().lower()
    return value

class RegistrationForm(FlaskForm):
    username = StringField(
        "Username", 
        filters=[normalize],
        validators=[
            DataRequired(message="Username obbligatorio"), 
            Length(min=3, max=50, message="Da 3 a 50 caratteri"),
            Regexp(r"^[A-Za-z0-9 ]+$", message="Solo lettere, numeri e spazi"),
        ]
    )

    email = StringField(
        "Email",
        filters=[normalize], 
        validators=[
            DataRequired(message="Email obbligatorio"), 
            Length(max=120),
            Email(message="Email non valida"),
        ]
    )

    password = PasswordField(
        "Password", 
        validators=[
            DataRequired(message="Password obbligatoria"), 
            Length(min=8, max=128, message="Da 3 a 50 caratteri"),
        ]
    )

    confirm_password = PasswordField(
        "Conferma Password",
        validators=[
            DataRequired(message="Conferma obbligatoria"),
            EqualTo("password", message="Le password non corrispondono"),
        ]
    )

    submit = SubmitField("Registrati")

    # validate_username / validate_email: interrogano il database con lo stesso select usato nel seed e rifiutano i duplicati con un messaggio chiaro (unique=True resta come seconda difesa)
    def validate_username(self, field):
        exists = db.session.scalar(
            db.select(User).where(User.username == field.data)
        )
        if exists:
            raise ValidationError("Username già in uso")

    def validate_email(self, field):
        exists = db.session.scalar(
            db.select(User).where(User.email == field.data)
        )
        if exists:
            raise ValidationError("Email già registrata")

    # Funzione per validare le regole della password
    def validate_password(self, field):
        pwd = field.data or ""
        if not any(c.isupper() for c in pwd):
            raise ValidationError("Serve almeno una maiuscola")
        if not any(c.islower() for c in pwd):
            raise ValidationError("Serve almeno una minuscola")
        if not any(c.isdigit() for c in pwd):
            raise ValidationError("Serve almeno un numero")
        if not any(c in SAFE_SYMBOLS for c in pwd):
            raise ValidationError(f"Serve almeno un simbolo tra: {SAFE_SYMBOLS}")
        if any(bad in pwd for bad in FORBIDDEN_IN_PASSWORD):
            raise ValidationError("Caratteri non ammessi: ' \" ; --")
