from flask import Flask, request, jsonify
from symptoms_data import symptom_department

app = Flask(__name__)

@app.route("/")
def home():
    return "Virtual Doctor Assistant is running"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    symptom = data.get("symptom", "").lower()

    department = symptom_department.get(symptom, "General Physician")

    return jsonify({
        "symptom": symptom,
        "recommended_department": department
    })

if __name__ == "__main__":
    app.run(debug=True)