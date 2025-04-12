import os
from google.cloud import texttospeech

# ✅ Full path to your service account key file
KEY_PATH = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\rifa-key.json"

# ✅ Set the environment variable (if not already set)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = KEY_PATH

# ✅ Initialize the Google Cloud TTS client
client = texttospeech.TextToSpeechClient()

# ✅ Mapping of friendly labels to actual Google TTS voices
VOICE_MAP = {
    "Robotic (Studio)": "en-US-Studio-M",
    "Default Male": "en-US-Wavenet-D",
    "Female Voice": "en-US-Wavenet-F",
    "Old Man (UK)": "en-GB-Wavenet-B",
    "Tamil Female": "ta-IN-Wavenet-A",
    "Tamil Standard": "ta-IN-Standard-A",
    "Default": "en-US-Wavenet-D"  # ✅ fallback if voice is unknown
}

def generate_speech(text, output_path, voice="Default"):
    try:
        # ✅ Use direct voice value if it's valid, else fallback to default
        selected_voice = voice if voice in VOICE_MAP.values() else VOICE_MAP["Default"]

        # ✅ Extract language code from the voice name (e.g., en-US from en-US-Wavenet-D)
        language_code = "-".join(selected_voice.split("-")[:2])

        # ✅ Prepare TTS input and configuration
        synthesis_input = texttospeech.SynthesisInput(text=text)
        voice_params = texttospeech.VoiceSelectionParams(
            language_code=language_code,
            name=selected_voice
        )

        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3
        )

        # ✅ Synthesize speech
        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice_params,
            audio_config=audio_config
        )

        # ✅ Write the audio content to file
        with open(output_path, "wb") as out:
            out.write(response.audio_content)

        return True
    except Exception as e:
        print("Error:", e)
        return False
