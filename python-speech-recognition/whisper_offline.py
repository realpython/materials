"""Transcribe the sample audio files offline with faster-whisper.

The first run downloads the Whisper models from the Hugging Face Hub.
"""

import speech_recognition as sr

r = sr.Recognizer()
harvard = sr.AudioFile("audio_files/harvard.wav")
jackhammer = sr.AudioFile("audio_files/jackhammer.wav")

with harvard as source:
    audio = r.record(source)
print(repr(r.recognize_faster_whisper(audio)))

with jackhammer as source:
    audio = r.record(source)
print(repr(r.recognize_faster_whisper(audio)))
print(r.recognize_faster_whisper(audio, show_dict=True))
print(repr(r.recognize_faster_whisper(audio, language="en")))

# Choosing a model size
for model in ["tiny", "base", "small"]:
    print(model, repr(r.recognize_faster_whisper(audio, model=model)))
