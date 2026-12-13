# Student Grade Manager

A student grade management web application built with Python and Flask.

## Features

- Add students and their grades.
- Validate grades (0–100).
- Calculate average and highest grades.
- Automatically determine Passed or Failed status.
- Delete student records.
- Get student data through a REST API.

## Technologies

- Python 3.12
- Flask 3.1.2
- Pytest
- Docker
- Jenkins
- Git and GitHub

## Project Structure

```text
student-grade-manager/
├── app.py
├── grades.py
├── test_grades.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
└── README.md
```

## Installation and Usage

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 in your browser.

## Running Tests

```bash
pytest -v
```

**Test result:** 10 tests passed.

## REST API

**Endpoint:** `GET /api/students`

Example JSON response:

```json
[
  {
    "grade": 80,
    "id": 1,
    "name": "Behruz",
    "status": "Passed"
  }
]
```

## Docker

Build the image:

```bash
docker build -t student-grade-manager .
```

Run the container:

```bash
docker run -d --name grade-manager -p 5000:5000 student-grade-manager
```

## Jenkins CI/CD Pipeline

The Jenkins pipeline automates five stages:

1. Checkout – retrieves code from GitHub.
2. Test – runs automated Pytest tests.
3. Build – creates a Docker image.
4. Deploy – runs the application container.
5. Verify – checks the REST API.

**Latest pipeline result:** SUCCESS.

All 10 automated tests passed, Docker image built successfully, and API verification returned a valid JSON response.