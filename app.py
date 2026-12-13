
from flask import Flask, request, redirect, url_for, render_template_string, jsonify
from grades import (
    calculate_average,
    get_highest_grade,
    is_valid_grade,
    get_status
)

app = Flask(__name__)

students = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Grade Manager</title>
    <style>
        body {
            font-family: Arial;
            max-width: 900px;
            margin: 40px auto;
            background: #f4f4f4;
        }
        .container {
            background: white;
            padding: 25px;
            border-radius: 10px;
        }
        input, button {
            padding: 10px;
            margin: 5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: left;
        }
        th {
            background: #eeeeee;
        }
        .stats {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Student Grade Manager</h1>

    <h2>Add Student</h2>
    <form method="POST" action="/add">
        <input name="name" placeholder="Student name" required>
        <input name="grade" type="number" min="0" max="100"
               placeholder="Grade" required>
        <button type="submit">Add Student</button>
    </form>

    {% if error %}
        <p style="color:red">{{ error }}</p>
    {% endif %}

    <h2>Statistics</h2>
    <div class="stats">
        <p>Students: {{ count }}</p>
        <p>Average: {{ average }}</p>
        <p>Highest: {{ highest }}</p>
        <p>Passed: {{ passed }}</p>
        <p>Failed: {{ failed }}</p>
    </div>

    <h2>Student List</h2>
    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Grade</th>
            <th>Status</th>
            <th>Action</th>
        </tr>

        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.grade }}</td>
            <td>{{ student.status }}</td>
            <td>
                <form method="POST"
                      action="/delete/{{ student.id }}">
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</div>
</body>
</html>
"""


@app.route("/")
def home():
    grades = [s["grade"] for s in students]

    return render_template_string(
        HTML,
        students=students,
        count=len(students),
        average=calculate_average(grades),
        highest=get_highest_grade(grades),
        passed=sum(1 for s in students if s["status"] == "Passed"),
        failed=sum(1 for s in students if s["status"] == "Failed"),
        error=request.args.get("error")
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    grade_text = request.form.get("grade", "")

    try:
        grade = int(grade_text)
    except (ValueError, TypeError):
        return redirect(url_for("home", error="Grade must be an integer."))

    if not name:
        return redirect(url_for("home", error="Name is required."))

    if not is_valid_grade(grade):
        return redirect(url_for("home", error="Grade must be between 0 and 100."))

    student = {
        "id": max((s["id"] for s in students), default=0) + 1,
        "name": name,
        "grade": grade,
        "status": get_status(grade)
    }

    students.append(student)
    return redirect(url_for("home"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return redirect(url_for("home"))


@app.route("/api/students")
def api_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
