# ============================================================
# voice_output.py — Text to Speech (offline, free)
# ============================================================
# pyttsx3 works completely offline using Windows built-in voices

import pyttsx3

# Initialize TTS engine once
engine = pyttsx3.init()
engine.setProperty('rate', 175)     # Speaking speed (words per minute)
engine.setProperty('volume', 0.9)   # Volume (0.0 to 1.0)

# Auto-select an English voice if available
voices = engine.getProperty('voices')
for voice in voices:
    if 'english' in voice.name.lower() or 'zira' in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break


def speak(text: str):
    """Speaks the given text out loud."""
    print(f"🔊 Agent: {text}")
    engine.say(text)
    engine.runAndWait()
