import os
import requests
from shutil import copyfile
import io
from google.cloud import speech , texttospeech
from google.oauth2 import service_account
from pydub import AudioSegment
from whisper.audio import load_audio, log_mel_spectrogram
import numpy as np
import scipy.io.wavfile
import wave

# ✅ Direct ElevenLabs API Key (hardcoded for now)
GOOGLE_CLOUD_CREDENTIALS = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\rifa-key.json"

# ✅ Voice Map for friendly naming
VOICE_MAP = {
    "Default": {"language_code": "en-US", "name": "en-US-Wavenet-D"},
    "Female": {"language_code": "en-US", "name": "en-US-Wavenet-F"},
    "Male": {"language_code": "en-US", "name": "en-US-Wavenet-B"},
    "Narrator": {"language_code": "en-GB", "name": "en-GB-Wavenet-B"},
    "Tamil": {"language_code": "ta-IN", "name": "ta-IN-Wavenet-A"},
}

# ✅ Generate speech from text using Google Cloud TTS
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

        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3
        )

        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice_params,
            audio_config=audio_config
        )

        with open(output_path, "wb") as out:
            out.write(response.audio_content)
            print(f"✅ Audio saved to {output_path}")
        return output_path

    except Exception as e:
        print("❌ Google TTS generation failed:", e)
        return None


# ✅ Mimic from file (placeholder - just copies the audio)
def mimic_from_file(input_path, output_path, voice="Rachel"):
    try:
        copyfile(input_path, output_path)
        return True
    except Exception as e:
        print("❌ Error mimicking from file:", e)
        return False
# ✅ Convert audio to Google-compatible WAV format using whisper + scipy


# ✅ Transcribe audio using Google Speech-to-Text (no .env)
def force_mono_wav(filepath):
    """Ensure the audio file is mono (single channel)"""
    audio = AudioSegment.from_file(filepath)
    if audio.channels > 1:
        print("🎧 Converting to mono...")
        audio = audio.set_channels(1)
        mono_path = filepath.replace(".wav", "_mono.wav")
        audio.export(mono_path, format="wav")
        return mono_path
    return filepath

def get_sample_rate(filepath):
    """Get the sample rate from WAV file"""
    with wave.open(filepath, "rb") as wav_file:
        return wav_file.getframerate()

def transcribe_audio(filepath):
    try:
        if not filepath.endswith(".wav"):
            raise Exception("Only WAV files are supported without ffmpeg")

        # ✅ Step 1: Force to mono if needed
        filepath = force_mono_wav(filepath)

        credential_path = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\rifa-key.json"
        credentials = service_account.Credentials.from_service_account_file(credential_path)
        client = speech.SpeechClient(credentials=credentials)

        # ✅ Step 2: Detect sample rate
        sample_rate = get_sample_rate(filepath)
        print(f"📈 Sample Rate Detected: {sample_rate}")

        with io.open(filepath, "rb") as audio_file:
            content = audio_file.read()

        audio = speech.RecognitionAudio(content=content)

        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=sample_rate,
            language_code="en-US"
        )

        response = client.recognize(config=config, audio=audio)

        transcript = " ".join([result.alternatives[0].transcript for result in response.results])
        print("🧠 Transcription from Google:", transcript)
        return transcript

    except Exception as e:
        print("❌ Google transcription failed:", e)
        return ""