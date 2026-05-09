from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Text
from models import db


class Direction(db.Model):
    __tablename__ = "directions"
    id: Mapped[int] = mapped_column(primary_key=True)
    street: Mapped[str] = mapped_column(Text)
    country: Mapped[str] = mapped_column(Text)

    def __repr__(self):
        return f"Direction(id=({self.id!r}), street=({self.street!r}), country=({self.country!r}))"
