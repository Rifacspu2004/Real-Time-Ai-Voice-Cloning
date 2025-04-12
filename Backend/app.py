from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
import os
import glob

from voice_processing import generate_speech  # Make sure this is defined correctly

app = Flask(__name__)
CORS(app)

# Directory to store generated audio files
AUDIO_DIR = os.path.join("static", "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

# Optional: Cleanup old audio files
def cleanup_old_files():
    now = datetime.now()
    for file_path in glob.glob(os.path.join(AUDIO_DIR, "*.mp3")):
        created_time = datetime.fromtimestamp(os.path.getctime(file_path))
        if now - created_time > timedelta(hours=1):
            os.remove(file_path)

@app.route("/")
def home():
    return jsonify({"message": "Welcome to RIFATH'S MIMICRY Voice API"})

@app.route("/mimic_voice", methods=["POST"])
def mimic_voice():
    data = request.get_json()
    text = data.get("text")
    voice_label = data.get("voice", "Default")  # Accept frontend voice label like "Robotic", "Old Man", etc.

    if not text:
        return jsonify({"error": "Missing 'text' in request"}), 400

    # Cleanup old audio files
    cleanup_old_files()

    # Generate unique filename using timestamp
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
    filename = f"mimic_{timestamp}.mp3"
    output_path = os.path.join(AUDIO_DIR, filename)

    # Generate speech using the selected voice
    success = generate_speech(text, output_path, voice_label)

    if not success:
        return jsonify({"error": "Voice generation failed"}), 500

    # Return the relative URL to the generated audio
    return jsonify({
        "audioPath": f"/static/audio/{filename}"
    })

if __name__ == "__main__":
    app.run(debug=True)
