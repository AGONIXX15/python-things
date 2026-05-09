from flask import Blueprint, abort, render_template, request
from controllers.user_controller import get_users, create_user, delete_user, update_user
from typing import Optional

user_bp = Blueprint("users", __name__, url_prefix="/users")


@user_bp.route("/")
def index():
    return render_template("users/index.html")


@user_bp.route("/read")
def read():
    users = get_users()
    return render_template("users/read_users.html", users=users)


@user_bp.route("/add_user", methods=["POST", "GET"])
def form_user():
    if request.method == "POST":
        name: Optional[str] = request.form.get("name", type=str)
        age: Optional[int] = request.form.get("age", type=int)
        if create_user(name, age):
            return "usuario ha sido creado"
    return render_template("users/form_user.html")


@user_bp.route("/delete", methods=["DELETE", "GET"])
def delete():
    if request.method == "DELETE":
        id: Optional[int] = request.form.get("id", type=int)
        if delete_user(id):
            return "ha sido eliminado con exito"
        return "No se ha encontrado el id a eliminar"
    users = get_users()
    return render_template("users/delete_user.html", users=users)


@user_bp.route("/update", methods=["POST", "GET"])
def update():
    if request.method == "POST":
        id: Optional[int] = request.form.get("id", type=int)
        name: Optional[str] = request.form.get("name", type=str)
        age: Optional[int] = request.form.get("age", type=int)
        if update_user(id, name, age):
            return "ha sido actualizado"
        return "no pudo ser actualizado"
    users = get_users()
    return render_template("users/update_users.html", users=users)
