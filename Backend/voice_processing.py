import os
import asyncio

import edge_tts
from faster_whisper import WhisperModel
from pydub import AudioSegment
from shutil import copyfile
from deep_translator import GoogleTranslator
from aksharamukha import transliterate

# ============================================
# Load Faster-Whisper Model (Load Once)
# ============================================
MODEL = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

# ============================================
# Voice Map (Edge-TTS)
# ============================================
VOICE_MAP = {

    # ---------- English ----------
    "US Male": "en-US-GuyNeural",
    "US Female": "en-US-AriaNeural",

    "British Male": "en-GB-RyanNeural",
    "British Female": "en-GB-SoniaNeural",

    "Australian Male": "en-AU-WilliamNeural",
    "Australian Female": "en-AU-NatashaNeural",

    # ---------- Tamil ----------
    "Tamil Male": "ta-IN-ValluvarNeural",
    "Tamil Female": "ta-IN-PallaviNeural",

    # ---------- Malayalam ----------
    "Malayalam Male": "ml-IN-MidhunNeural",
    "Malayalam Female": "ml-IN-SobhanaNeural",

    # ---------- Hindi ----------
    "Hindi Male": "hi-IN-MadhurNeural",
    "Hindi Female": "hi-IN-SwaraNeural",
}

VOICE_LANGUAGE = {
    "US Male": "en",
    "US Female": "en",

    "British Male": "en",
    "British Female": "en",

    "Australian Male": "en",
    "Australian Female": "en",

    "Tamil Male": "ta",
    "Tamil Female": "ta",

    "Malayalam Male": "ml",
    "Malayalam Female": "ml",

    "Hindi Male": "hi",
    "Hindi Female": "hi",
}


# ============================================
# Text to Speech (Edge-TTS)
# ============================================
def generate_speech(
    text,
    output_path,
    voice="US Male",
    mode="Native",
    detected_language=None
):
    try:

        if not text.strip():
            print("❌ Empty text supplied.")
            return None

        voice_name = VOICE_MAP.get(
            voice,
            "en-US-GuyNeural"
        )

        voice_language = VOICE_LANGUAGE.get(
            voice,
            "en"
        )

        print("\n========== VOICE MIMIC ==========")
        print(f"Voice Label : {voice}")
        print(f"Voice Name  : {voice_name}")
        print(f"Voice Lang  : {voice_language}")
        print(f"Input Lang  : {detected_language}")
        print(f"Mode        : {mode}")
        print(f"Text        : {text}")
        print("=================================\n")

        async def tts():

            rate = "+0%"
            pitch = "+0Hz"

            if mode == "Accent":
                rate = "-8%"
                pitch = "+2Hz"

            elif mode == "Professional":
                rate = "-12%"
                pitch = "-2Hz"

            communicate = edge_tts.Communicate(
                text=text,
                voice=voice_name,
                rate=rate,
                pitch=pitch
            )

            await communicate.save(output_path)

        asyncio.run(tts())

        print("✅ Speech generated successfully")
        print(f"📁 Saved to: {output_path}")

        return output_path

    except Exception as e:

        print(f"❌ Edge-TTS Error: {e}")

        return None
# ============================================
# Audio Conversion
# Supports:
# mp3
# wav
# m4a
# opus
# ogg
# webm
# flac
# aac
# etc...
# ============================================
def convert_to_mono_wav(filepath):
    try:

        audio = AudioSegment.from_file(filepath)

        audio = (
            audio
            .set_frame_rate(16000)
            .set_channels(1)
        )

        output_wav = os.path.splitext(filepath)[0] + "_converted.wav"

        audio.export(
            output_wav,
            format="wav"
        )

        print(f"✅ Converted: {output_wav}")

        return output_wav

    except Exception as e:
        print(f"❌ Audio conversion failed: {e}")
        raise


# ============================================
# Speech to Text
# Faster-Whisper
# Automatic Language Detection
# ============================================
def transcribe_audio(filepath):

    wav_path = None

    try:

        wav_path = convert_to_mono_wav(filepath)

        segments, info = MODEL.transcribe(
            wav_path,
            beam_size=5
        )

        transcript = ""

        for segment in segments:
            transcript += segment.text + " "

        transcript = transcript.strip()

        print("\n==============================")
        print("🌍 Language :", info.language)
        print("📝 Transcript :", transcript)
        print("==============================\n")

        return {
            "text": transcript,
            "language": info.language
        }

    except Exception as e:

        print(f"❌ Transcription Error: {e}")

        return {
            "text": "",
            "language": "unknown"
        }

    finally:

        if wav_path and os.path.exists(wav_path):
            try:
                os.remove(wav_path)
            except:
                pass


# ============================================
# Dummy Mimic (Optional)
# ============================================
def mimic_from_file(input_path, output_path, voice="US Male"):
    try:

        copyfile(input_path, output_path)

        return True

    except Exception as e:

        print(f"❌ File Copy Error: {e}")

        return False
    
def translate_text(text, source_lang, target_lang):
    try:
        if source_lang == target_lang:
            return text

        translated = GoogleTranslator(
            source=source_lang,
            target=target_lang
        ).translate(text)

        return translated

    except Exception as e:
        print(f"Translation Error: {e}")
        return text
    
def transliterate_text(text, language):
    """
    Converts Indian language text into Latin letters
    while preserving pronunciation.
    """

    try:

        language_map = {
            "ta": "Tamil",
            "ml": "Malayalam",
            "hi": "Devanagari"
        }

        if language not in language_map:
            return text

        result = transliterate.process(
            language_map[language],
            "HK",
            text
        )

        return result

    except Exception as e:
        print("Transliteration Error:", e)
        return text
    
def phonetic_cleanup(text):

    replacements = {

        "aa": "a",
        "ii": "ee",
        "uu": "oo",

        "zh": "zh",

        "~n": "n",
        ".n": "n",

        ".t": "t",
        ".d": "d",

        ".l": "l",
        ".r": "r",

        ".m": "m",

        "thh": "th",
        "dhh": "dh",

        "shh": "sh"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text