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
    """Upload audio file → Auto Detect Language → Transcribe → Generate Speech"""

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    voice = request.form.get("voice", "US Male")
    mode = request.form.get("mode", "Native")

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    # Save uploaded file
    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    try:
        # Automatic transcription + language detection
        result = transcribe_audio(input_path)

        transcribed_text = result["text"]
        detected_language = result["language"]

        # Create output filename
        output_filename = f"{uuid.uuid4().hex}.mp3"
        output_path = os.path.join(AUDIO_FOLDER, output_filename)

        # Generate speech
        result_path = generate_speech(
            text=transcribed_text,
            output_path=output_path,
            voice=voice,
            mode=mode
        )

        if not result_path:
            return jsonify({
                "success": False,
                "error": "Voice generation failed"
            }), 500

        return jsonify({
            "success": True,
            "text": transcribed_text,
            "language": detected_language,
            "audioPath": f"/static/audio/{output_filename}"
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

    finally:
        try:
            if os.path.exists(input_path):
                os.remove(input_path)
                print(f"🗑 Deleted uploaded file: {input_path}")
        except Exception as e:
            print(f"⚠ Cleanup failed: {e}")