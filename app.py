
from flask import Flask, render_template, request, jsonify
from detector import check_url

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    data = request.get_json() or {}
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "Please enter a URL"}), 400

    if len(url) > 2048:
        return jsonify({"error": "URL is too long"}), 400

    result = check_url(url)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
