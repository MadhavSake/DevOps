# Stage 1: install dependencies into a separate folder
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Stage 2: the small runtime image
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 \
    PORT=8080
WORKDIR /app

# run as a non-root user
RUN useradd --create-home --uid 10001 appuser

COPY --from=builder /install /usr/local
COPY app.py .

USER appuser
EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')" || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
