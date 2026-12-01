import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    app_version = os.getenv("APP_VERSION", "v1.0")
    app_msg = os.getenv("APP_MSG", "Kubernetes + Minikube ConfigMap")
    return f"""
    <!DOCTYPE html>
    <html lang="uk">
    <head>
        <meta charset="UTF-8">
        <title>Flask App on Kubernetes v2.0</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background: #f4f7fb; color: #1e293b; }}
            .card {{ background: #fff; padding: 24px 32px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); max-width: 600px; }}
            h1 {{ color: #0d9488; margin-top: 0; }}
            .badge {{ display: inline-block; background: #ccfbf1; color: #0f766e; padding: 4px 12px; border-radius: 16px; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Hello from Flask app on Kubernetes v2.0!</h1>
            <p><span class="badge">Image: flask-k8s-app:2.0 | Config Version: {app_version}</span></p>
            <p><strong>ConfigMap message:</strong> {app_msg}</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
