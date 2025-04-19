import os
import requests
from shutil import copyfile
import io
from google.cloud import speech
from google.oauth2 import service_account

# ✅ Direct ElevenLabs API Key (hardcoded for now)
ELEVEN_API_KEY = "sk_ec6d30436b44c5f674eea2bc4fea7b15b509f5ecf1fa082b"

# ✅ Voice IDs from ElevenLabs Dashboard
VOICE_MAP = {
    "Rachel": "EXAVITQu4vr4xnSDxMaL",
    "Domi": "pnInz6obpgDQGcFmaJgB",
    "Antoni": "ErXwobaYiN019PkySvjV",
    "Bella": "FvJj5cT3nEjNWYzb8T14",
    "Elli": "MF3mGyEYCl7XYWbV9V6O",
    "Arnold": "VR6AewLTigWG4xSOukaG",
    "Default": "EXAVITQu4vr4xnSDxMaL"
}

# ✅ Generate speech from text using ElevenLabs
def generate_speech(text, output_path, voice="Rachel", output_dir="static/audio"):
    try:
        voice_id = VOICE_MAP.get(voice, VOICE_MAP["Default"])

        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "xi-api-key": ELEVEN_API_KEY,
            "Content-Type": "application/json"
        }
        data = {
            "text": text,
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75
            }
        }

        response = requests.post(url, headers=headers, json=data)

        if response.status_code == 200:
            with open(output_path, "wb") as f:
                f.write(response.content)
            return output_path
        else:
            print("❌ Error from ElevenLabs:", response.status_code, response.text)
            return None

    except Exception as e:
        print("❌ Exception occurred during speech generation:", e)
        return None

# ✅ Mimic from file (placeholder - just copies the audio)
def mimic_from_file(input_path, output_path, voice="Rachel"):
    try:
        copyfile(input_path, output_path)
        return True
    except Exception as e:
        print("❌ Error mimicking from file:", e)
        return False

# ✅ Transcribe audio using Google Speech-to-Text (no .env)
def transcribe_audio(filepath):
    try:
        # ✅ Load credentials directly from file path (REPLACE this with your actual JSON file path)
        credential_path = "C:/Users/FAZIL RIFATH/Downloads/rifa-key.json"  # 🟡 Replace this
        credentials = service_account.Credentials.from_service_account_file(credential_path)
        client = speech.SpeechClient(credentials=credentials)

        with io.open(filepath, "rb") as audio_file:
            content = audio_file.read()

        audio = speech.RecognitionAudio(content=content)

        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.ENCODING_UNSPECIFIED,
            language_code="en-US"
        )

        response = client.recognize(config=config, audio=audio)

        transcript = " ".join([result.alternatives[0].transcript for result in response.results])
        print("🧠 Transcription from Google:", transcript)
        return transcript

    except Exception as e:
        print("❌ Google transcription failed:", e)
        return ""
