from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


# ---------- ЛР 4: контактная форма ----------
@app.route("/")
def index():
    return redirect(url_for("contact"))


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        errors = []
        if not name:
            errors.append("Укажите имя.")
        if not email:
            errors.append("Укажите email.")
        elif "@" not in email:
            errors.append("Некорректный email.")
        if not message:
            errors.append("Укажите сообщение.")
        if errors:
            return render_template("contact.html", errors=errors, name=name, email=email, message=message)
        return redirect(url_for("contact_success"))
    return render_template("contact.html", errors=None, name="", email="", message="")


@app.route("/contact/success")
def contact_success():
    return render_template("contact_success.html")


# ---------- ЛР 8: простое API для нагрузочного тестирования ----------
@app.route("/api/health")
def api_health():
    """Лёгкий endpoint для проверки доступности и нагрузки."""
    return {"status": "ok", "service": "lab8-api"}


@app.route("/api/items")
def api_items():
    """Endpoint, возвращающий список (имитация чтения данных)."""
    items = [{"id": i, "name": f"Item {i}"} for i in range(1, 11)]
    return {"items": items, "count": len(items)}


if __name__ == "__main__":
    app.run(debug=True, port=5000)
