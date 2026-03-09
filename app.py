from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def calculate(a: float, b: float, operation: str):
    """Выполняет арифметическую операцию. Возвращает (результат, ошибка)."""
    try:
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        return None, "Введите числа"

    if operation == "+":
        return a + b, None
    if operation == "-":
        return a - b, None
    if operation == "*":
        return a * b, None
    if operation == "/":
        if b == 0:
            return None, "Деление на ноль невозможно"
        return a / b, None
    return None, "Неизвестная операция"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calc():
    data = request.get_json() or request.form
    a = data.get("a", data.get("num1"))
    b = data.get("b", data.get("num2"))
    op = data.get("operation", data.get("op", "+")).strip()

    if a is None or b is None or a == "" or b == "":
        return jsonify({"error": "Введите оба числа", "result": None})

    result, error = calculate(a, b, op)
    if error:
        return jsonify({"error": error, "result": None})
    return jsonify({"result": result, "error": None})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
