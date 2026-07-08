from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Cohort Compass backend is running 🧭"


@app.route("/health")
def health():
    return {"status": "ok"}, 200
