"""Transcribe speech from your default microphone.

Requires PyAudio and a working microphone.
"""

import speech_recognition as sr

r = sr.Recognizer()
mic = sr.Microphone()

print(sr.Microphone.list_microphone_names())

print("Say something!")
with mic as source:
    r.adjust_for_ambient_noise(source)
    audio = r.listen(source, timeout=5, phrase_time_limit=10)

try:
    print(repr(r.recognize_google(audio)))
except sr.UnknownValueError:
    print("Unable to recognize speech")
