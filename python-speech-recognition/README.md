# The Ultimate Guide to Speech Recognition With Python

This folder contains the sample code for the Real Python tutorial [The Ultimate Guide to Speech Recognition With Python](https://realpython.com/python-speech-recognition/).

## Setup

Create and activate a virtual environment, then install the pinned dependencies. You need Python 3.10 or later. The code was tested on Python 3.14. At the time of writing, faster-whisper doesn't install on Python 3.15:

```console
$ python -m pip install -r requirements.txt
```

PyAudio needs the PortAudio library. On Ubuntu or Debian, run `sudo apt-get install build-essential python3-dev portaudio19-dev` first. On macOS, run `brew install portaudio` first. See the tutorial for details.

## Usage

Run the scripts from this folder, so that they can find the files in `audio_files/`:

- `audio_files.py` transcribes `harvard.wav` and `jackhammer.wav` with the Google Web Speech API, including the `offset`, `duration`, and noise examples.
- `whisper_offline.py` transcribes the same files offline with Whisper through faster-whisper.
- `microphone.py` transcribes a phrase from your default microphone.
- `guessing_game.py` is the "Guess the Word" game:

```console
$ python guessing_game.py
```

The audio files are Harvard Sentences from the [Open Speech Repository](http://www.voiptroubleshooter.com/open_speech/index.html).
