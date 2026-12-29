
from pathlib import Path
from flask import Flask, Response, send_from_directory, request, abort
from plots import generate_sine_plot
from datetime import datetime

BASE_DIR = Path(__file__).parent

app = Flask(__name__)

# Log invalid URLs
@app.errorhandler(404)
def log_invalid_url(error):
    with open(BASE_DIR / "invalid_urls.txt", "a") as f:
        f.write(f"{datetime.now()} - {request.path}\n")

    return "Not found", 404


# API POST test
@app.route("/api_post_test", methods=["POST"])
def api_post_test():
    data = request.get_json(silent=True)

    print("Received:", repr(data))

    if data and data.get("message") ==  "ping":
        return {"message": "pong"}

    return {"message": "Invalid input"}, 400


# API GET test
@app.route("/api_get_test", methods=["GET"])
def api_get_test():
    message = request.args.get("message")

    print("Received:", repr(message))

    if message == "ping":
        return {"message": "pong"}

    return {"message": "Invalid input"}, 400


# Sine plot
@app.route("/test")
def test():
    content = generate_sine_plot()

    return Response(
        content,
        status=200,
        mimetype="image/png"
    )


# CSS and JavaScript
@app.route("/static/<filename>")
def static_files(filename):

    if filename not in ("style.css", "script.js", "temp.js"):
        # return "Not found", 404
        abort(404)

    path = BASE_DIR / "static" / filename

    if not path.is_file():
        # return "Not found", 404
        abort(404)

    return send_from_directory(
        BASE_DIR / "static",
        filename
    )


# HTML
@app.route("/")
def index():
    html_path = BASE_DIR / "templates" / "index.html"

    try:
        return Response(
            html_path.read_bytes(),
            status=200,
            mimetype="text/html"
        )
    except FileNotFoundError:
        return "Page not found", 404


if __name__ == "__main__":
    app.run(debug=True)
