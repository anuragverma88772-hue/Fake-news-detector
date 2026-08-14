from flask import Flask, render_template, request, jsonify
import joblib
import os


app = Flask(__name__)


# -----------------------------
# Load ML Model
# -----------------------------

MODEL_PATH = "model/fake_news_model.pkl"
VECTORIZER_PATH = "model/tfidf_vectorizer.pkl"


if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
    raise FileNotFoundError(
        "Model files not found. Run train_model.py first."
    )


model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


# -----------------------------
# Home Page
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Prediction API
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No data received."
        }), 400

    title = data.get("title", "").strip()
    text = data.get("text", "").strip()

    if not title and not text:
        return jsonify({
            "success": False,
            "message": "Please enter a news headline or article."
        }), 400

    content = title + " " + text

    # Convert text into TF-IDF
    transformed_text = vectorizer.transform([content])

    # Prediction
    prediction = model.predict(transformed_text)[0]

    # Probability
    probabilities = model.predict_proba(transformed_text)[0]

    fake_probability = probabilities[0]
    real_probability = probabilities[1]

    # Result
    if prediction == 0:
        result = "Fake"
        confidence = fake_probability * 100
        risk = "HIGH"
    else:
        result = "Real"
        confidence = real_probability * 100

        if confidence >= 80:
            risk = "LOW"
        elif confidence >= 60:
            risk = "MEDIUM"
        else:
            risk = "HIGH"

    return jsonify({
        "success": True,
        "result": result,
        "confidence": round(confidence, 2),
        "fake_probability": round(fake_probability * 100, 2),
        "real_probability": round(real_probability * 100, 2),
        "risk": risk
    })


# -----------------------------
# Run Application
# -----------------------------

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )