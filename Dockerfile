FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py grades.py database.py ./

RUN mkdir -p /data

ENV DATABASE_PATH=/data/students.db

EXPOSE 5000

CMD ["python", "app.py"]