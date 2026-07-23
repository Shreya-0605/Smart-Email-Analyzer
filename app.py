from flask import Flask, request, jsonify, render_template

from analyzer import analyze_email


app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    """Render simple HTML frontend for the analyzer."""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_endpoint():
    """
    Analyze an email.
    Expected JSON payload:
    {
        "subject": "<email subject>",
        "message": "<email body>"
    }
    """
    if not request.is_json:
        return jsonify({"error": "Request content-type must be application/json"}), 400

    payload = request.get_json(silent=True) or {}
    subject = payload.get("subject", "")
    message = payload.get("message", "")

    if not subject and not message:
        return jsonify({"error": "Both 'subject' and 'message' are empty."}), 400

    try:
        result = analyze_email(subject, message)
    except Exception as exc:  # pragma: no cover - generic safety net
        return jsonify({"error": f"Unexpected error during analysis: {exc}"}), 500

    return jsonify(result), 200


if __name__ == "__main__":
    # Run development server
    app.run(host="0.0.0.0", port=5000, debug=True)

