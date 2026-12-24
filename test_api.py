
import pytest

from app import app
from database import create_table


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_get_students(client):
    response = client.get("/api/students")

    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_add_student_page(client):
    response = client.get("/")

    assert response.status_code == 200


def test_update_student_not_found(client):
    response = client.put(
        "/api/students/99999",
        json={"name": "Test Student", "grade": 90}
    )

    assert response.status_code == 404
    assert response.json["error"] == "Student not found."


def test_update_student_invalid_grade(client):
    response = client.put(
        "/api/students/99999",
        json={"name": "Test Student", "grade": 150}
    )

    assert response.status_code == 400
    assert response.json["error"] == (
        "Grade must be an integer between 0 and 100."
    )
