from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import String, Integer
from models import db


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    age: Mapped[int] = mapped_column(Integer)

    def __repr__(self):
        return f"User(id=({self.id!r}), name=({self.name!r}), age=({self.age!r}))"

