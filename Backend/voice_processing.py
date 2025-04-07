import os
from google.cloud import texttospeech

# ✅ Full path to your service account key file
KEY_PATH = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\google-key.json"

# ✅ Initialize the Google Cloud TTS client
client = texttospeech.TextToSpeechClient.from_service_account_file(KEY_PATH)

def generate_speech(text, output_path, voice="default"):
    try:
        from google.cloud import texttospeech
        import os

        # Load credentials
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "google-key.json"

        client = texttospeech.TextToSpeechClient()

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
