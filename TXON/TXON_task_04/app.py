from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection, create_table

app = Flask(__name__)
app.secret_key = "task-manager-secret-key"

# Create database table
create_table()


@app.route("/")
def index():
    connection = get_db_connection()

    tasks = connection.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    total_tasks = connection.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    completed_tasks = connection.execute(
        "SELECT COUNT(*) FROM tasks WHERE completed = 1"
    ).fetchone()[0]

    pending_tasks = total_tasks - completed_tasks

    connection.close()

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )


# Add a new task
@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if not title:
        flash("Please enter a task!", "error")
        return redirect(url_for("index"))

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )

    connection.commit()
    connection.close()

    flash("Task added successfully!", "success")
    return redirect(url_for("index"))


# Mark task as completed or pending
@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    connection = get_db_connection()

    connection.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
    """, (task_id,))

    connection.commit()
    connection.close()

    return redirect(url_for("index"))


# Delete a task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()

    flash("Task deleted successfully!", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)