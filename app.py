from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SECRET_KEY"] = "development-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


@app.route("/")
def index():
    posts = [
        {
            "title": "Welcome to the Blog",
            "content": "This is the starter Flask blog application.",
            "author": "Admin",
        },
        {
            "title": "Software Quality Assurance",
            "content": "This project will demonstrate testing, security, and CI practices.",
            "author": "Premice",
        },
    ]

    return render_template("index.html", posts=posts)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)