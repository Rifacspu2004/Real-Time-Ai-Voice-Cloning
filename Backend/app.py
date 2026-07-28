from turtle import mode

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
import os
import glob
import traceback  # Added missing import
from werkzeug.utils import secure_filename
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

        text = data.get("text", "").strip()
        voice_label = data.get("voice", "US Male")

        # Voice Mimic always behaves like Accent Mode
        mode = "Accent"

        if not text:
            return jsonify({"error": "Please enter some text."}), 400

        from voice_processing import (
            generate_speech,
            transliterate_text,
            phonetic_cleanup,
            VOICE_LANGUAGE
        )

        # ==========================================
        # Detect language from typed text
        # ==========================================
        def detect_script(text):

            for ch in text:

                code = ord(ch)

                # Tamil
                if 0x0B80 <= code <= 0x0BFF:
                    return "ta"

                # Malayalam
                if 0x0D00 <= code <= 0x0D7F:
                    return "ml"

                # Devanagari (Hindi)
                if 0x0900 <= code <= 0x097F:
                    return "hi"

            return "en"

        detected_language = detect_script(text)

        target_language = VOICE_LANGUAGE.get(
            voice_label,
            detected_language
        )

        # ==========================================
        # Transliterate ONLY if languages differ
        # ==========================================
        if detected_language != target_language:

            text = transliterate_text(
                text,
                detected_language
            )

            text = phonetic_cleanup(
                text
            )

        cleanup_old_files()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"voice_{timestamp}.mp3"
        output_path = os.path.join(
            AUDIO_DIR,
            output_filename
        )

        print("\n========== VOICE MIMIC ==========")
        print("Voice :", voice_label)
        print("Mode  :", mode)
        print("Detected :", detected_language)
        print("Target   :", target_language)
        print("Final Text :", text)
        print("=================================\n")

        if not os.access(AUDIO_DIR, os.W_OK):
            return jsonify({
                "error": "Server cannot write to audio directory"
            }), 500

        result_path = generate_speech(
            text=text,
            output_path=output_path,
            voice=voice_label,
            mode=mode,
            detected_language=detected_language
        )

        if not result_path:
            return jsonify({
                "error": "Voice generation failed"
            }), 500

        return jsonify({
            "success": True,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except PermissionError as pe:
        traceback.print_exc()
        return jsonify({
            "error": "Permission denied",
            "details": str(pe)
        }), 500

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            "error": str(e)
        }), 500
        
# ... [rest of your routes remain unchanged] ...
# === Route: Mimic from Uploaded Voice File ===
@app.route("/mimic_from_file", methods=["POST"])
def mimic_from_file_route():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    voice_label = request.form.get("voice", "US Male")
    mode = request.form.get("mode", "Native")

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)

    try:
        from voice_processing import (
            transcribe_audio,
            generate_speech,
            translate_text,
            transliterate_text,
            phonetic_cleanup,
            VOICE_LANGUAGE
        )

        # ============================================
        # Step 1 : Speech -> Text
        # ============================================
        result = transcribe_audio(filepath)

        transcribed_text = result["text"]
        detected_language = result["language"]

        # ============================================
        # Step 2 : Selected Voice Language
        # ============================================
        target_language = VOICE_LANGUAGE.get(
            voice_label,
            detected_language
        )

        # ============================================
        # Native Mode
        # ============================================
        if mode == "Native":

            if detected_language != target_language:

                return jsonify({
                    "success": False,
                    "error":
                        "Native Mode only supports the original language.\n\n"
                        "Voice generation is blocked.\n"
                        "Display Transcribed Text is still available.\n\n"
                        "Choose a voice of the same language or switch to Accent / Professional Mode."
                }), 400

        # ============================================
        # Professional Mode
        # ============================================
        elif mode == "Professional":

            if detected_language == target_language:

                return jsonify({
                    "success": False,
                    "error":
                        "Professional Mode is only for language translation.\n\n"
                        "The selected voice is already in the same language.\n"
                        "Choose another language or switch to Native / Accent Mode."
                }), 400

            transcribed_text = translate_text(
                text=transcribed_text,
                source_lang=detected_language,
                target_lang=target_language
            )

        # ============================================
        # Accent Mode
        # ============================================
        elif mode == "Accent":

            if detected_language != target_language:

                transcribed_text = transliterate_text(
                    transcribed_text,
                    detected_language
                )

                transcribed_text = phonetic_cleanup(
                    transcribed_text
                )

        # ============================================
        # Debug
        # ============================================
        print("\n========== Accent Debug ==========")
        print("Detected Language :", detected_language)
        print("Target Language   :", target_language)
        print("Mode              :", mode)
        print("Final Text        :", transcribed_text)
        print("==================================\n")

        # ============================================
        # Generate Speech
        # ============================================
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        output_filename = f"voice_{timestamp}.mp3"

        output_path = os.path.join(
            AUDIO_DIR,
            output_filename
        )

        result_path = generate_speech(
            text=transcribed_text,
            output_path=output_path,
            voice=voice_label,
            mode=mode,
            detected_language=detected_language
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
            "translatedLanguage": target_language,
            "mode": mode,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({
            "success": False,
            "error": f"Failed to process voice file: {str(e)}"
        }), 500

    finally:
        import time
        time.sleep(0.5)

        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"🗑 Deleted uploaded file: {filepath}")

        except PermissionError:
            print(f"⚠ File is still in use: {filepath}")

        except Exception as e:
            print(f"❌ Cleanup failed: {e}")
# === Route: Custom Text + Uploaded File ===
@app.route("/mimic_custom", methods=["POST"])
def mimic_custom_route():
    try:
        # Check required inputs
        if "file" not in request.files or "text" not in request.form:
            return jsonify({"error": "Missing file or text input"}), 400

        file = request.files["file"]

        voice_label = request.form.get("voice", "US Male")
        mode = request.form.get("mode", "Native")
        new_text = request.form["text"]

        # Save uploaded file (optional, kept for future voice cloning)
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_DIR, filename)
        file.save(filepath)

        # Create unique output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"voice_{timestamp}.mp3"
        output_path = os.path.join(AUDIO_DIR, output_filename)

        # Generate speech
        result_path = generate_speech(
            text=new_text,
            output_path=output_path,
            voice=voice_label,
            mode=mode
        )

        if not result_path:
            return jsonify({"error": "Voice generation failed"}), 500

        return jsonify({
            "success": True,
            "audioPath": f"/static/audio/{os.path.basename(result_path)}"
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": f"Processing failed: {str(e)}"
        }), 500

    finally:
        # Delete uploaded file
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"🗑 Deleted uploaded file: {filepath}")
        except Exception as e:
            print(f"⚠ Cleanup failed: {e}")
    
@app.route('/transcribe', methods=['POST'])
def transcribe():

    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']

    voice_label = request.form.get("voice", "US Male")
    mode = request.form.get("mode", "Native")

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)

    try:
        from voice_processing import (
            transcribe_audio,
            translate_text,
            VOICE_LANGUAGE
        )

        # =====================================
        # Speech → Text
        # =====================================
        result = transcribe_audio(filepath)

        transcribed_text = result["text"]
        detected_language = result["language"]

        # =====================================
        # Selected Voice Language
        # =====================================
        target_language = VOICE_LANGUAGE.get(
            voice_label,
            detected_language
        )

        # =====================================
        # Native Mode
        # Show original transcription
        # =====================================
        if mode == "Native":
            pass

        # =====================================
        # Professional Mode
        # Show translated text
        # =====================================
        elif mode == "Professional":

            if detected_language == target_language:

                return jsonify({
                    "success": False,
                    "error":
                        "Professional Mode is only for translation.\n\n"
                        "Please choose a voice from another language."
                }), 400

            transcribed_text = translate_text(
                text=transcribed_text,
                source_lang=detected_language,
                target_lang=target_language
            )

        # =====================================
        # Accent Mode
        # Show original transcription
        # =====================================
        elif mode == "Accent":
            pass

        return jsonify({
            "success": True,
            "transcribedText": transcribed_text,
            "language": detected_language,
            "translatedLanguage": target_language,
            "mode": mode
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

    finally:
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
        except Exception:
            pass
# === Start Server ===
if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)