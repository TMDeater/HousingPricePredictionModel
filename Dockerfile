FROM python:3.12-slim AS builder

ENV PIP_NO_CACHE_DIR=1

WORKDIR /build

COPY requirements.txt .
RUN python -m pip install --upgrade pip && \
    python -m pip install --prefix=/install -r requirements.txt


FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/usr/local/lib/python3.12/site-packages

WORKDIR /app

RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

COPY --from=builder /install /usr/local
COPY src ./src
COPY models ./models

RUN chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

CMD ["python", "-c", "import uvicorn; from src.config import API_HOST, API_PORT, LOG_LEVEL, API_WORKERS; uvicorn.run('src.app:app', host=API_HOST, port=API_PORT, log_level=LOG_LEVEL, workers=API_WORKERS)"]
