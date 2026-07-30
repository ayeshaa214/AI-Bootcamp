from flask import Flask, request, jsonify
import joblib
import json

app = Flask(__name__)

model = joblib.load("model_v3.joblib")

with open("model_metadata.json") as f:
    metadata = json.load(f)


@app.route("/models", methods=["GET"])
def models():
    return jsonify(metadata)


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    features = data["features"]

    prediction = model.predict([features])

    return jsonify({
        "prediction": int(prediction[0])
    })


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)