from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from views.user_view import user_bp
from models import db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////home/sebastian/autoestudio_python/pagina_web/db/database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


with app.app_context():
    db.init_app(app)

app.register_blueprint(user_bp)


@app.route("/", methods=["GET"])
def index():
    return "<h1>hola mundo</h1>\n"


if __name__ == '__main__':
    app.run(debug=True)
