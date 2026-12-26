"""Transcribe the sample audio files with the Google Web Speech API.

Run this script from the folder that contains `audio_files/`.
"""

import speech_recognition as sr

r = sr.Recognizer()
harvard = sr.AudioFile("audio_files/harvard.wav")
jackhammer = sr.AudioFile("audio_files/jackhammer.wav")

# Using record() to capture data from a file
with harvard as source:
    audio = r.record(source)
print(type(audio))
print(repr(r.recognize_google(audio)))

# Capturing segments with offset and duration
with harvard as source:
    audio = r.record(source, duration=4)
print(repr(r.recognize_google(audio)))

with harvard as source:
    audio1 = r.record(source, duration=4)
    audio2 = r.record(source, duration=4)
print(repr(r.recognize_google(audio1)))
print(repr(r.recognize_google(audio2)))

with harvard as source:
    audio = r.record(source, offset=4, duration=3)
print(repr(r.recognize_google(audio)))

with harvard as source:
    audio = r.record(source, offset=4.7, duration=2.8)
print(repr(r.recognize_google(audio)))

# The effect of noise on speech recognition
with jackhammer as source:
    audio = r.record(source)
print(repr(r.recognize_google(audio)))

with jackhammer as source:
    r.adjust_for_ambient_noise(source)
    audio = r.record(source)
try:
    print(repr(r.recognize_google(audio)))
except sr.UnknownValueError:
    print("UnknownValueError: the API couldn't recognize any words")

with jackhammer as source:
    r.adjust_for_ambient_noise(source, duration=0.5)
    audio = r.record(source)
print(repr(r.recognize_google(audio)))
print(r.recognize_google(audio, show_all=True))
