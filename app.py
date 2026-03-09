from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "lab3-secret-key"

VALID_CREDENTIALS = {"user": "password"}


@app.route("/")
def index():
    if session.get("username"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if VALID_CREDENTIALS.get(username) == password:
            session["username"] = username
            return redirect(url_for("dashboard"))
        return render_template("login.html", error="Неверный логин или пароль")
    return render_template("login.html", error=None)


@app.route("/dashboard")
def dashboard():
    if not session.get("username"):
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"])


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
