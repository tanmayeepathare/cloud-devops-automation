
import os
import hmac
from functools import wraps
from flask import Flask, render_template, jsonify, request
from datetime import datetime
from dotenv import load_dotenv
from prometheus_flask_exporter import PrometheusMetrics
from aws_s3 import upload_file

load_dotenv()

app = Flask(__name__)
metrics = PrometheusMetrics(app)


# API key authentication decorator
def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        expected_key = os.getenv("API_KEY")
        provided_key = request.headers.get("X-API-Key", "")

        if not expected_key:
            return jsonify({
                "status": "error",
                "message": "API authentication is not configured"
            }), 503

        if not hmac.compare_digest(provided_key, expected_key):
            return jsonify({
                "status": "error",
                "message": "Unauthorized"
            }), 401

        return f(*args, **kwargs)

    return decorated_function


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "Cloud Operations Dashboard",
        "time": datetime.now().isoformat()
    }


@app.route("/api/status")
def api_status():
    return jsonify({
        "application": "Cloud Operations Dashboard",
        "status": "healthy"
    })


# Protected AWS S3 upload route
@app.route("/api/upload-log", methods=["POST"])
@require_api_key
def upload_log():
    result = upload_file(
        "cloudops-test.log",
        "logs/cloudops-test.log"
    )

    if result:
        return jsonify({
            "status": "success",
            "message": "Application log uploaded to AWS S3"
        }), 200

    return jsonify({
        "status": "error",
        "message": "S3 upload failed"
    }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )
