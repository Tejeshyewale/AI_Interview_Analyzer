"""
voice_utils.py — server-side TTS/STT utilities (optional fallback).

NOTE: The primary voice system in this project uses the browser's
Web Speech API (SpeechSynthesis + SpeechRecognition) directly via
st.components.v1.html in app.py.
These server-side functions are kept as optional fallback utilities.
"""


def speak_text(text: str):
    """Server-side TTS using pyttsx3 (plays on the server machine)."""
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass   # Silently skip if not available


def speech_to_text(audio_file) -> str:
    """Convert uploaded WAV audio to text via Google Speech Recognition."""
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        with sr.AudioFile(audio_file) as source:
            audio = r.record(source)
        return r.recognize_google(audio)
    except Exception:
        return ""