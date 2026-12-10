from app.extensions import db
from app.models import Role # Lo importiamo perche dobbiamo creare oggetti Role

DEFAULT_ROLES = ("user", "admin")
# Tupla con i nomi dei ruoli iniziali

def seed_roles():
    """Insert the default roles if they do not exist yet."""

    for name in DEFAULT_ROLES:
        existing_role = db.session.scalar(db.select(Role).where(Role.name == name))
        # Corrisponde a: SELECT * FROM roles WHERE name ==....
        # Restituisce il primo risultato come oggetto Role oppure None se non trova nulla
        if existing_role is None:
            db.session.add(Role(name=name))
        # Se il ruolo non esiste crea un oggetto Role e lo aggiunge alla sessione (non anccora sul db, è in attesa)
    db.session.commit()
    # Applica al db tutto quello che è in attesa

