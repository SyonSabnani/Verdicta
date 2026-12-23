from flask import Flask, render_template, request, jsonify
from backend.processor import analyze_reviews

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("reviews", "")
    
    if not text.strip():
        return jsonify({"error": "No reviews provided"}), 400

    result = analyze_reviews(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)