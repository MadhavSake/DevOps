import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "dev")
REDIS_HOST = os.getenv("REDIS_HOST")


def get_hits():
    """Count hits in Redis when REDIS_HOST is set. Otherwise return None."""
    if not REDIS_HOST:
        return None
    import redis

    client = redis.Redis(host=REDIS_HOST, port=6379, socket_connect_timeout=2)
    return client.incr("hits")


@app.get("/")
def index():
    return jsonify(
        message="Hello from DevOps",
        version=APP_VERSION,
        hits=get_hits(),
        host=socket.gethostname(),
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
