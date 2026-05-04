from datetime import datetime, timezone

from flask import Flask, jsonify


app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        {
            "message": "AutoDeploy Flask app is running",
            "status": "ok",
            "endpoints": ["/", "/health", "/time"],
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


@app.get("/time")
def current_time():
    return jsonify(
        {
            "timezone": "UTC",
            "iso_time": datetime.now(timezone.utc).isoformat(),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
