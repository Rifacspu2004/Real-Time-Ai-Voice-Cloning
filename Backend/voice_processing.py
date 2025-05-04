import os
import io
import requests
from shutil import copyfile
from pydub import AudioSegment
from google.cloud import speech, texttospeech
from google.oauth2 import service_account 
import time

# ✅ Path to your Google Cloud credentials
GOOGLE_CLOUD_CREDENTIALS = r"C:\Users\FAZIL RIFATH\rifaths-mimicry\Backend\rifa-key.json"

# ✅ Voice mapping for TTS
VOICE_MAP = {
    # Standard Voices
    "Default": {"language_code": "en-US", "name": "en-US-Wavenet-D"},
    "US Male (Natural)": {"language_code": "en-US", "name": "en-US-Wavenet-D"},
    "US Female (Natural)": {"language_code": "en-US", "name": "en-US-Wavenet-F"},
    "US Male 2 (Deep)": {"language_code": "en-US", "name": "en-US-Wavenet-B"},
    "British Male": {"language_code": "en-GB", "name": "en-GB-Wavenet-B"},
    "British Female": {"language_code": "en-GB", "name": "en-GB-Wavenet-A"},
    "Australian Female": {"language_code": "en-AU", "name": "en-AU-Wavenet-A"},

    # Enhanced Tamil Voices
    "Tamil Male": {"language_code": "ta-IN", "name": "ta-IN-Wavenet-A", 
                  "pitch": -3.2, "speaking_rate": 0.92,
                  "effects_profile_id": ["large-automotive-class-device"]},
    
    "Tamil Female (Authentic)": {"language_code": "ta-IN", "name": "ta-IN-Wavenet-B",
                                "pitch": 3.8, "speaking_rate": 1.12,
                                "effects_profile_id": ["wearable-class-device"],
                                "voice_style": "happy"},  # Adds natural warmth

    # Enhanced Malayalam Voices
    "Malayalam Male": {"language_code": "ml-IN", "name": "ml-IN-Wavenet-A",
                      "pitch": -2.8, "speaking_rate": 0.94},
    
    "Malayalam Female": {"language_code": "ml-IN", "name": "ml-IN-Wavenet-B",
                        "pitch": 3.5, "speaking_rate": 1.08},

    # Special Character Voices (Improved)
    "Old Man (Authentic)": {"language_code": "en-US", "name": "en-US-Wavenet-J",
                           "pitch": -6.4, "speaking_rate": 0.82,
                           "effects_profile_id": ["telephony-class-application"],
                           "voice_style": "depressed"},  # Adds gravelly effect
                           
    "Child (Playful)": {"language_code": "en-US", "name": "en-US-Wavenet-A",
                       "pitch": 6.8, "speaking_rate": 1.32,
                       "effects_profile_id": ["small-bluetooth-speaker-class-device"]},
                       
    "Robotic (Sci-Fi)": {"language_code": "en-US", "name": "en-US-Wavenet-D",
                        "pitch": 0, "speaking_rate": 1.0,
                        "effects_profile_id": ["telephony-class-application"],
                        "voice_style": "robot",
                        "audio_gain_db": -3.5},  # Makes it more synthetic
                        
    "Storyteller (Dramatic)": {"language_code": "en-GB", "name": "en-GB-Wavenet-F",
                              "pitch": -3.0, "speaking_rate": 0.88,
                              "effects_profile_id": ["large-home-entertainment-class-device"]}
}

# ✅ Generate speech using Google Cloud TTS
import time  # Add this import at the top with your other imports

def generate_speech(text, output_path, voice="Default"):
    """Generate speech using Google Cloud TTS with enhanced error handling and voice parameter support."""
    try:
        # 1. Validate inputs
        if not text or not isinstance(text, str):
            raise ValueError("Input text must be a non-empty string")
            
        if voice not in VOICE_MAP:
            print(f"⚠️ Voice '{voice}' not found. Using default voice.")
            voice = "Default"
            
        voice_config = VOICE_MAP[voice]
        
        # 2. Initialize client
        try:
            credentials = service_account.Credentials.from_service_account_file(GOOGLE_CLOUD_CREDENTIALS)
            client = texttospeech.TextToSpeechClient(credentials=credentials)
        except Exception as auth_error:
            raise ConnectionError(f"Failed to initialize TTS client: {str(auth_error)}")

        # 3. Prepare request components
        synthesis_input = texttospeech.SynthesisInput(text=text)
        
        voice_params = texttospeech.VoiceSelectionParams(
            language_code=voice_config["language_code"],
            name=voice_config["name"]
        )
        
        # Build audio config with safe defaults
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            pitch=voice_config.get("pitch", 0),
            speaking_rate=voice_config.get("speaking_rate", 1.0),
            effects_profile_id=voice_config.get("effects_profile_id", [])
        )

        # 4. Execute with retry logic
        max_retries = 2
        last_error = None
        
        for attempt in range(max_retries + 1):
            try:
                response = client.synthesize_speech(
                    input=synthesis_input,
                    voice=voice_params,
                    audio_config=audio_config
                )
                
                # 5. Save the audio file
                try:
                    with open(output_path, "wb") as out:
                        out.write(response.audio_content)
                    print(f"✅ Successfully generated voice '{voice}' at {output_path}")
                    return output_path
                except IOError as file_error:
                    raise IOError(f"Failed to save audio file: {str(file_error)}")
                    
            except Exception as api_error:
                last_error = api_error
                if attempt < max_retries:
                    print(f"⚠️ Attempt {attempt + 1} failed, retrying... Error: {str(api_error)}")
                    time.sleep(1 * (attempt + 1))  # Exponential backoff
                continue
                
        raise RuntimeError(f"TTS API failed after {max_retries} attempts. Last error: {str(last_error)}")

    except Exception as e:
        error_msg = f"❌ TTS generation failed for voice '{voice}': {str(e)}"
        print(error_msg)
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
