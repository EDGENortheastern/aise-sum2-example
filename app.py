import os

import certifi
from dotenv import load_dotenv
from flask import Flask, jsonify
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# Load variables from a local .env file if present (never committed).
load_dotenv()

# Connection string comes from the environment, defaulting to a local MongoDB.
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")

app = Flask(__name__)

# MongoClient connects lazily, so the app still boots if MongoDB is unreachable.
client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000,
    tlsCAFile=certifi.where(),
)
db = client["cohort_compass"]


@app.route("/")
def home():
    return "Cohort Compass backend is running 🧭"


@app.route("/health")
def health():
    return {"status": "ok"}, 200


@app.route("/db-check")
def db_check():
    """Confirm the MongoDB connection is working."""
    try:
        client.admin.command("ping")
        return jsonify({"database": "connected", "db_name": db.name}), 200
    except PyMongoError as exc:
        return jsonify({"database": "unavailable", "error": str(exc)}), 503
