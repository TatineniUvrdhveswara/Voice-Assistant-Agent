# voice_input.py
import whisper
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import tempfile
import os
import warnings
from config import WHISPER_MODEL, WAKE_DURATION, COMMAND_DURATION

print("⚙️  Loading Whisper model...")
model = whisper.load_model(WHISPER_MODEL)
print("✅ Whisper ready!")


def record_audio(duration=6, sample_rate=16000):
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='float32'
    )
    sd.wait()
    return audio, sample_rate


def audio_to_text(duration):
    """Record audio and convert to text."""
    try:
        audio, rate = record_audio(duration=duration)

        # Silence check
        if np.abs(audio).max() < 0.01:
            return None

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            wav.write(tmp.name, rate, (audio * 32767).astype(np.int16))
            temp_path = tmp.name

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            result = model.transcribe(temp_path)

        os.unlink(temp_path)
        text = result["text"].strip().lower()

        if len(text) < 2:
            return None

        return text

    except KeyboardInterrupt:
        raise
    except Exception as e:
        print(f"❌ Audio error: {e}")
        return None


def listen_for_wake_word():
    """Short listen — checks for wake word."""
    text = audio_to_text(duration=WAKE_DURATION)
    if text:
        print(f"🔍 Heard: '{text}'")  # ← shows what was heard
    return text


def listen_for_command():
    """Full 6s listen — captures full command."""
    print("🎤 Listening for command...")
    text = audio_to_text(duration=COMMAND_DURATION)
    if text:
        print(f"📝 You said: '{text}'")
    return text