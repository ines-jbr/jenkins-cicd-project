from flask import Flask, render_template, jsonify
import socket
from datetime import datetime, timezone
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return render_template(
        "index.html",
        app_name="DevOps CI/CD Project",
        version=APP_VERSION,
        hostname=socket.gethostname(),
        current_time=datetime.now(timezone.utc).strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        ),
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": APP_VERSION,
        "hostname": socket.gethostname()
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)