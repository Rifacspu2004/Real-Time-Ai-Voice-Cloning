import os
from google.cloud import texttospeech
from dotenv import load_dotenv

# ✅ Load the .env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

# ✅ Get key path securely
KEY_PATH = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

# ✅ Initialize the Google Cloud TTS client
client = texttospeech.TextToSpeechClient.from_service_account_file(KEY_PATH)

def generate_speech(text, output_path, voice="default"):
    try:
        synthesis_input = texttospeech.SynthesisInput(text=text)
        voice_params = texttospeech.VoiceSelectionParams(
            language_code="en-US", name="en-US-Wavenet-D"
        )
        audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)

        response = client.synthesize_speech(
            input=synthesis_input, voice=voice_params, audio_config=audio_config
        )

        with open(output_path, "wb") as out:
            out.write(response.audio_content)

        return True
    except Exception as e:
        print("Error:", e)
        return False
