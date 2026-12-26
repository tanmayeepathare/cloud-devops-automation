
from flask import Flask, render_template, jsonify
from datetime import datetime
from prometheus_flask_exporter import PrometheusMetrics
from aws_s3 import upload_file

app = Flask(__name__)
metrics = PrometheusMetrics(app)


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


# AWS S3 upload route
@app.route("/api/upload-log", methods=["POST"])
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
        debug=True,
        use_reloader=False
    )
