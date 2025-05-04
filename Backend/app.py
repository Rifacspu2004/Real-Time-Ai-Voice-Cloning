from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
import os
import glob
import traceback  # Added missing import
from werkzeug.utils import secure_filename
import whisper
from voice_processing import generate_speech
from routes import routes

app = Flask(__name__)

# === CORS Configuration ===
CORS(app, resources={
    r"/*": {
        "origins": ["http://localhost:*", "http://127.0.0.1:*"],
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})

# Register routes from routes.py
app.register_blueprint(routes)

# === Directory Setup ===
AUDIO_DIR = os.path.join("static", "audio")
UPLOAD_DIR = os.path.join("uploads")

try:
    # Create directories with explicit permissions
    os.makedirs(AUDIO_DIR, exist_ok=True, mode=0o777)  # Read/write for everyone
    os.makedirs(UPLOAD_DIR, exist_ok=True, mode=0o777)
    
    # Verify directory permissions
    if not os.access(AUDIO_DIR, os.W_OK):
        raise PermissionError(f"Cannot write to directory: {AUDIO_DIR}")
except Exception as e:
    print(f"✗ Critical directory error: {str(e)}")
    raise  

# === Cleanup Old Files ===
def cleanup_old_files():
    now = datetime.now()
    for file_path in glob.glob(os.path.join(AUDIO_DIR, "*.mp3")):
        created_time = datetime.fromtimestamp(os.path.getctime(file_path))
        if now - created_time > timedelta(hours=1):
            os.remove(file_path)

# === Home Route ===
@app.route("/")
def home():
    return jsonify({"message": "Welcome to RIFATH'S MIMICRY Voice API"})

# === Route: Text to Mimicked Voice ===
@app.route("/mimic_voice", methods=["POST"])
def mimic_voice_route():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data received"}), 400
            
        text = data.get("text")
        voice_label = data.get("voice", "Default")

        if not text:
            return jsonify({"error": "Missing 'text' in request"}), 400

        cleanup_old_files()

        # Create a secure output path
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"voice_{timestamp}.mp3"
        output_path = os.path.join(AUDIO_DIR, output_filename)

        print(f"Attempting to generate speech: {text[:50]}...")

        # Verify we can write to the directory
        if not os.access(AUDIO_DIR, os.W_OK):
            return jsonify({"error": "Server cannot write to audio directory"}), 500

        result_path = generate_speech(
            text=text,
            output_path=output_path,
            voice=voice_label
        )

        if not result_path:
            return jsonify({"error": "Voice generation failed"}), 500

        return jsonify({
            "success": True,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except PermissionError as pe:
        traceback.print_exc()
        return jsonify({
            "error": "Permission denied",
            "details": str(pe),
            "solution": "Please check directory permissions for 'static/audio'"
        }), 500
    except Exception as e:
        traceback.print_exc()
        return jsonify({
            "error": "Internal server error",
            "details": str(e)
        }), 500

# ... [rest of your routes remain unchanged] ...
# === Route: Mimic from Uploaded Voice File ===
@app.route("/mimic_from_file", methods=["POST"])
def mimic_from_file_route():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    voice_label = request.form.get("voice", "Default")
    language_code = request.form.get("language", "en-US")  # Default to English if not provided

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)

    try:
        from voice_processing import transcribe_audio

        # Google transcription with specified language
        transcribed_text = transcribe_audio(filepath, language_code=language_code)

        # Generate unique output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"voice_{timestamp}.mp3"
        output_path = os.path.join(AUDIO_DIR, output_filename)

        from voice_processing import generate_speech
        result_path = generate_speech(
            text=transcribed_text,
            voice=voice_label,
            output_path=output_path
        )

        if not result_path:
            return jsonify({"error": "Voice generation failed"}), 500

        return jsonify({
            "text": transcribed_text,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": f"Failed to process voice file: {str(e)}"}), 500

# === Route: Custom Text + Uploaded File ===
@app.route("/mimic_custom", methods=["POST"])
def mimic_custom_route():
    try:
        if "file" not in request.files or "text" not in request.form:
            return jsonify({"error": "Missing file or text input"}), 400

        file = request.files["file"]
        voice_label = request.form.get("voice", "Default")
        new_text = request.form["text"]

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_DIR, filename)
        file.save(filepath)

        result_path = generate_speech(
            text=new_text,
            output_dir=AUDIO_DIR,
            voice=voice_label
        )

        if not result_path:
            return jsonify({"error": "Voice generation failed"}), 500

        return jsonify({
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": f"Processing failed: {str(e)}"}), 500
    
@app.route('/transcribe', methods=['POST'])
def transcribe():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
        
    file = request.files['file']
    language = request.form.get('language', 'en')
    
    # Save file temporarily
    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)
    
    try:
        from voice_processing import transcribe_audio
        # Implement your transcription logic here (e.g., using Whisper)
        transcribed_text = transcribe_audio(filepath, language)
        
        return jsonify({
            'transcribedText': transcribed_text
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        # Clean up temporary file
        if os.path.exists(filepath):
            os.remove(filepath)    
   
# === Start Server ===
if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)