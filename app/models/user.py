from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.extensions import db, login_manager
from flask_login import UserMixin

# db.Model dice a User di essere una tabella
# UserMixin aggiunge i metodi per Flask-Login
class User(db.Model, UserMixin):
    # Nome reale della tabella nel database
    __tablename__ = "users"

    # Colonna con un intero e primary_key
    id: Mapped[int] = mapped_column(primary_key=True)

    # Colonna con testo di masssimo 50 caratteri, UNIQUE, e non puo essere NULL
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    
    password_hash: Mapped[str] = mapped_column(String(256), nullable=False)

    # Chiave esterna verso role.id - colonna che collega le due tabelle
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)   

    # Relationship è una comodità di python, user.role restituisce direttamente l'oggetto Role è SQLAlchemy esegue da solo la query o la JOIN. (Si puo scrivere user.role.name)
    # back_populates collega i due lati della stessa relazione (user.role <-> role.users) e che restano sincronizzati: se imposto user.role = admin_role, admin_role.users contiene subito quell'utente.
    role: Mapped["Role"] = relationship(back_populates="users")

    # La foreing_key sta sul lato 'molti'/'N' e relationship su entrambi lati 
    profile: Mapped["Profile | None"] = relationship(
        back_populates="user", 
        uselist=False, #Restituisce un solo oggetto, non una lista
        cascade="all, delete-orphan")

# Requisito imprescindibile di Flask-Login per mantenere attiva la sessione utente tra le richieste HTTP.
@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    return db.session.get(User, int(user_id))