from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.extensions import db

class Role(db.Model):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    # Relazione 1-N(1 role ha N users) per quello list[User]
    users: Mapped[list["User"]] = relationship(
        back_populates="role")