FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# папка под sqlite файл
RUN mkdir -p /data

ENV PYTHONUNBUFFERED=1

# по умолчанию запуск не задаём — зададим через docker-compose
