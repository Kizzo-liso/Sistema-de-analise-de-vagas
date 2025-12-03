FROM python:3.9-slim

WORKDIR /app

COPY pyproject.toml ./
RUN pip install --no-cache-dir poetry && poetry install --no-root

COPY src/ ./src/

CMD ["python", "src/crawler.py"]