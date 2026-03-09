from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Хранение в памяти (сбрасывается при перезапуске)
todos = []
next_id = 1


def get_todos():
    return todos


@app.route("/")
def index():
    return render_template("index.html", todos=get_todos())


@app.route("/add", methods=["POST"])
def add():
    global next_id
    text = request.form.get("text", "").strip()
    # Баг 1: разрешено добавлять пустую задачу (нет валидации)
    todos.append({"id": next_id, "text": text, "done": False})
    next_id += 1
    return redirect(url_for("index"))


@app.route("/toggle/<int:todo_id>")
def toggle(todo_id):
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = not t["done"]
            break
    return redirect(url_for("index"))


@app.route("/delete/<int:todo_id>")
def delete(todo_id):
    # Баг 2: всегда удаляется первый элемент списка, а не выбранный
    if todos:
        todos.pop(0)
    return redirect(url_for("index"))


@app.route("/clear_completed", methods=["POST"])
def clear_completed():
    # Баг 3: очищаются все задачи, а не только выполненные
    todos.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
