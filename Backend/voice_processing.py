import os
import io
import requests
from shutil import copyfile
from pydub import AudioSegment
from google.cloud import speech, texttospeech
from google.oauth2 import service_account

# ✅ Path to your Google Cloud credentials
GOOGLE_CLOUD_CREDENTIALS = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\rifa-key.json"

# ✅ Voice mapping for TTS
VOICE_MAP = {
    "Default": {"language_code": "en-US", "name": "en-US-Wavenet-D"},
    "Female": {"language_code": "en-US", "name": "en-US-Wavenet-F"},
    "Male": {"language_code": "en-US", "name": "en-US-Wavenet-B"},
    "Narrator": {"language_code": "en-GB", "name": "en-GB-Wavenet-B"},
    "Tamil": {"language_code": "ta-IN", "name": "ta-IN-Wavenet-A"},
}

# ✅ Generate speech using Google Cloud TTS
def generate_speech(text, output_path, voice="Default"):
    try:
        credentials = service_account.Credentials.from_service_account_file(GOOGLE_CLOUD_CREDENTIALS)
        client = texttospeech.TextToSpeechClient(credentials=credentials)

        voice_config = VOICE_MAP.get(voice, VOICE_MAP["Default"])

        synthesis_input = texttospeech.SynthesisInput(text=text)
        voice_params = texttospeech.VoiceSelectionParams(
            language_code=voice_config["language_code"],
            name=voice_config["name"]
        )
        audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)

        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice_params,
            audio_config=audio_config
        )

        with open(output_path, "wb") as out:
            out.write(response.audio_content)
        print(f"✅ Voice generated at {output_path}")
        return output_path

    except Exception as e:
        print(f"❌ Google TTS generation failed: {e}")
        return None

# ✅ Transcribe audio using Google Speech-to-Text
def transcribe_audio(filepath, language_code="en-US"):
    try:
        # ✅ Convert uploaded file to Google STT compatible mono wav
        wav_path = convert_to_mono_wav(filepath)

        credentials = service_account.Credentials.from_service_account_file(GOOGLE_CLOUD_CREDENTIALS)
        client = speech.SpeechClient(credentials=credentials)

        with io.open(wav_path, "rb") as audio_file:
            content = audio_file.read()

        audio = speech.RecognitionAudio(content=content)
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=16000,
            language_code=language_code,  # ✅ Accepts any dynamic language
        )

        response = client.recognize(config=config, audio=audio)

        transcript = " ".join([result.alternatives[0].transcript for result in response.results])
        print(f"🧠 Transcription ({language_code}):", transcript)
        return transcript

    except Exception as e:
        print(f"❌ Google transcription failed: {e}")
        return ""

# ✅ Convert any audio (mp3, ogg, opus, etc.) to mono WAV 16kHz
def convert_to_mono_wav(filepath):
    try:
        audio = AudioSegment.from_file(filepath)
        audio = audio.set_frame_rate(16000).set_channels(1)  # 16kHz, Mono
        output_wav_path = filepath.replace(".", "_converted.") + "wav"
        audio.export(output_wav_path, format="wav")
        print(f"✅ Converted to WAV: {output_wav_path}")
        return output_wav_path

    except Exception as e:
        print(f"❌ Audio conversion failed: {e}")
        raise Exception("Audio conversion failed")

# ✅ Dummy mimic from file (still basic)
def mimic_from_file(input_path, output_path, voice="Default"):
    try:
        copyfile(input_path, output_path)
        return True
    except Exception as e:
        print(f"❌ Error copying file: {e}")
        return False
