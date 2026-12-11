from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
# from flask_session import Session

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
# sess = Session()

