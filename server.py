
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
MEDIA_DIR = BASE_DIR / "media"

UPLOAD_DIR.mkdir(exist_ok=True)
MEDIA_DIR.mkdir(exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB

ALLOWED_EXTENSIONS = {"mp3", "wav"}


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "kingfisher.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    if "audio" not in request.files:
        return jsonify({"error": "No audio file supplied"}), 400

    audio = request.files["audio"]

    if not audio.filename:
        return jsonify({"error": "No file selected"}), 400

    filename = secure_filename(audio.filename)
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Only MP3 and WAV files are supported"}), 400

    # Save uploaded audio locally.
    audio_path = UPLOAD_DIR / filename
    audio.save(audio_path)

    # Demonstration response.
    # Replace this section with your audio analysis pipeline.
    return jsonify({
        "text": (
            "Thank you for your recording! Your audio was successfully "
            "received by Kingfisher. Actual bird identification and "
            "audio analysis will be added to the backend."
        )
    })


if __name__ == "__main__":
    print("Kingfisher is running at http://localhost:8000")
    app.run(host="127.0.0.1", port=8000, debug=False)
