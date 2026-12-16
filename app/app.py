from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import os
import socket

app = Flask(__name__)
metrics = PrometheusMetrics(app, group_by="endpoint")
VERSION = os.getenv("APP_VERSION", "1.0.0")

@app.get("/")
def home():
    return jsonify({
        "application": "Enterprise DevSecOps Demo",
        "status": "healthy",
        "version": VERSION,
        "hostname": socket.gethostname()
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.get("/ready")
def ready():
    return jsonify({"status": "ready"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
