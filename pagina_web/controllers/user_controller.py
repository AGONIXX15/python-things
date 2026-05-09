from typing import List
from models.user import User
from models import db


def get_users() -> List[User]:
    return User.query.all()


def create_user(name: str, age: int) -> bool:
    user = User(name=name, age=age)
    db.session.add(user)
    db.session.commit()


def delete_user(id: int) -> bool:
    """delete an user from the db"""
    user = User.query.get(id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return True
    return False


def update_user(id: int, dct: dict[str, str | int]) -> bool:
    user = User.query.get(id)
    if not user:
        return False
    user.name = dct["name"]
    user.age = dct["age"]
    db.session.commit()
    return True


if __name__ == '__main__':
    update_user(1, {"name": "sebastian", "age": 18})

