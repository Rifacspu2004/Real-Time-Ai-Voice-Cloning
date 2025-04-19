from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import uuid
from voice_processing import transcribe_audio, generate_speech

routes = Blueprint("routes", __name__)

UPLOAD_FOLDER = "uploads"
AUDIO_FOLDER = os.path.join("static", "audio")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

@routes.route("/mimic", methods=["POST"])
def mimic_voice():
    """Upload audio file → transcribe → mimic voice → return mimicked audio"""
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    voice = request.form.get("voice", "Default")

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    # Save uploaded file
    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    try:
        # 1. Transcribe original voice
        transcribed_text = transcribe_audio(input_path)

        # 2. Generate mimicked voice using ElevenLabs
        result_path = generate_speech(
            text=transcribed_text,
            voice=voice,
            output_dir=AUDIO_FOLDER
        )

        if not result_path:
            return jsonify({"error": "Voice generation failed"}), 500

        return jsonify({
            "text": transcribed_text,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except Exception as e:
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500
