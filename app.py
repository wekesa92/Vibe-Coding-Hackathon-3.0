from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# DB connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="flashcards_db"
)
cursor = db.cursor(dictionary=True)

# Hugging Face API
HF_API = os.getenv("HUGGINGFACE_API_TOKEN")
HF_URL = "https://api-inference.huggingface.co/models/deepset/roberta-base-squad2"

@app.route("/generate", methods=["POST"])
def generate():
    notes = request.json.get("notes")
    headers = {"Authorization": f"Bearer {HF_API}"}
    payload = {"inputs": notes, "parameters": {"max_length": 50}}

    response = requests.post(HF_URL, headers=headers, json=payload)
    return jsonify(response.json())

@app.route("/save", methods=["POST"])
def save():
    data = request.json
    question = data.get("question")
    answer = data.get("answer")

    cursor.execute("INSERT INTO flashcards (question, answer) VALUES (%s, %s)", (question, answer))
    db.commit()
    return jsonify({"status": "saved"})

@app.route("/cards", methods=["GET"])
def cards():
    cursor.execute("SELECT * FROM flashcards")
    return jsonify(cursor.fetchall())

if __name__ == "__main__":
    app.run(debug=True)
