from flask import Flask, render_template

app = Flask(__name__)

app.config["SECRET_KEY"] = "development-secret-key"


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
    app.run(debug=True)