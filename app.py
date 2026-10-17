import json
import os
from pathlib import Path

from flask import Flask, redirect, render_template_string, request, url_for


def create_app(data_file=None):
    app = Flask(__name__)

    # Store tasks in a JSON file so they remain after restarting.
    if data_file is None:
        data_file = os.environ.get(
            "TASK_DATA_FILE",
            str(Path(__file__).parent / "data" / "tasks.json")
        )

    data_path = Path(data_file)
    data_path.parent.mkdir(parents=True, exist_ok=True)

    def load_tasks():
        if not data_path.exists():
            return []

        try:
            with data_path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            app.logger.exception("Could not read the task data file.")
            return []

    def save_tasks(tasks):
        with data_path.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)

    PAGE = """
    <!doctype html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>My Task Manager</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 650px;
                margin: 40px auto;
                padding: 0 20px;
                background: #f4f6f8;
            }
            main {
                background: white;
                padding: 25px;
                border-radius: 12px;
            }
            input[type=text] {
                padding: 10px;
                width: 65%;
            }
            button {
                padding: 10px 14px;
                cursor: pointer;
            }
            li {
                margin: 15px 0;
            }
            .completed {
                text-decoration: line-through;
                color: gray;
            }
        </style>
    </head>
    <body>
        <main>
            <h1>My Task Manager</h1>
            <p>Add tasks and mark them as completed.</p>

            <form action="{{ url_for('add_task') }}" method="post">
                <input type="text" name="task"
                       placeholder="Enter a new task"
                       maxlength="200" required>
                <button type="submit">Add Task</button>
            </form>

            <h2>My Tasks</h2>
            {% if tasks %}
                <ul>
                {% for task in tasks %}
                    <li>
                        <span class="{{ 'completed' if task.completed else '' }}">
                            {{ task.title }}
                        </span>
                        {% if not task.completed %}
                            <form action="{{ url_for('complete_task', task_id=task.id) }}"
                                  method="post" style="display:inline">
                                <button type="submit">Complete</button>
                            </form>
                        {% else %}
                            <span>(Completed)</span>
                        {% endif %}
                    </li>
                {% endfor %}
                </ul>
            {% else %}
                <p>No tasks yet. Add your first task above!</p>
            {% endif %}
        </main>
    </body>
    </html>
    """

    @app.get("/")
    def index():
        return render_template_string(PAGE, tasks=load_tasks())

    @app.post("/add")
    def add_task():
        title = request.form.get("task", "").strip()

        if not title:
            return redirect(url_for("index"))

        tasks = load_tasks()
        next_id = max((task["id"] for task in tasks), default=0) + 1

        tasks.append({
            "id": next_id,
            "title": title[:200],
            "completed": False
        })

        save_tasks(tasks)
        return redirect(url_for("index"))

    @app.post("/complete/<int:task_id>")
    def complete_task(task_id):
        tasks = load_tasks()

        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                break

        save_tasks(tasks)
        return redirect(url_for("index"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)