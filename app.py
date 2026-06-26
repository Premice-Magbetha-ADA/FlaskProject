from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.security import generate_password_hash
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

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Username and password are required.")
            return redirect(url_for("register"))

        existing_user = User.query.filter_by(username=username).first()

        if existing_user:
            flash("Username is already taken.")
            return redirect(url_for("register"))

        new_user = User(
            username=username,
            password_hash=generate_password_hash(password),
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful. You can now log in.")
        return redirect(url_for("index"))

    return render_template("register.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)