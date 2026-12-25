
# Student Grade Manager

A student grade management web application built with Python and Flask. The application stores student records in an SQLite database and provides a web interface and REST API.

## Features

- Add new students and their grades.
- Validate grades between 0 and 100.
- Automatically determine Passed or Failed status.
- Calculate average and highest grades.
- Display student statistics.
- Delete student records.
- Retrieve student data through a REST API.
- Update student records through a REST API.
- Store data using SQLite.

## Technologies

- Python 3.12
- Flask 3.1.2
- SQLite
- Pytest
- Docker
- Jenkins
- Git and GitHub

## Project Structure

student-grade-manager/
|-- app.py
|-- database.py
|-- grades.py
|-- test_api.py
|-- test_grades.py
|-- requirements.txt
|-- Dockerfile
|-- Jenkinsfile
|-- students.db
|-- README.md

## Installation and Usage

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the application:

http://localhost:5000

## Running Tests

Install pytest:

```bash
pip install pytest
```

Run all tests:

```bash
pytest -v
```

**Latest test result: 14 tests passed.**

## REST API

### Get all students

**Endpoint:** `GET /api/students`

Returns all student records in JSON format.

### Update a student

**Endpoint:** `PUT /api/students/<student_id>`

Example JSON request:

```json
{
    "name": "Behruz",
    "grade": 95
}
```

The API validates the student name and grade before updating the database.

## Docker

Build the Docker image:

```bash
docker build -t student-grade-manager .
```

Run the container with persistent database storage:

```bash
docker volume create student-grade-data

docker run -d --name grade-manager \
    -p 5000:5000 \
    -v student-grade-data:/data \
    student-grade-manager
```

The Docker named volume stores the SQLite database separately from the container, so the data remains available when the container is recreated.

## Jenkins CI/CD Pipeline

The Jenkins pipeline automates five stages:

1. **Checkout** - retrieves source code from GitHub.
2. **Test** - runs automated tests using Pytest.
3. **Build** - builds the Docker image.
4. **Deploy** - deploys the application in a Docker container.
5. **Verify** - checks the REST API using curl.

The pipeline also uses a Docker named volume for persistent SQLite storage.

## Project Status

- Automated tests: 14 passed.
- Docker image: successfully built.
- Jenkins pipeline: SUCCESS.
- REST API: verified.

## System Architecture

The following diagram illustrates the architecture and CI/CD workflow of the Student Grade Manager project.

```mermaid
flowchart TD
    A["Developer"] -->|"git push"| B["GitHub Repository"]
    B -->|"pollSCM / checkout"| C["Jenkins Pipeline"]

    C --> D["Test: pytest"]
    D --> E["Build: Docker Image"]
    E --> F["Deploy: Docker Container"]
    F --> G["Verify: Flask API"]

    H["User / Browser"] -->|"HTTP Request"| I["Flask Application"]
    I -->|"SQL Queries"| J["SQLite Database"]
    J --- K["Docker Volume: student-grade-data"]
```
