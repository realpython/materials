# Playing and Recording Sound in Python

Sample code for the [Playing and Recording Sound in Python](https://realpython.com/playing-and-recording-sound-python/) tutorial on Real Python.

## Setup

The code was tested with Python 3.15. Most examples need the PortAudio library and, for MP3 and WMA files, `ffmpeg`. On Ubuntu and Debian, you can install both with:

```console
$ sudo apt install libportaudio2 portaudio19-dev ffmpeg
```

On macOS, use `brew install portaudio ffmpeg`. On Windows, the `sounddevice` and `PyAudio` wheels already contain PortAudio, and you can download `ffmpeg` from [ffmpeg.org](https://www.ffmpeg.org/download.html).

Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The folder includes a one-second, 440 Hz stereo `myfile.wav` that the scripts play and convert.

## Usage

### Play Audio

```console
(venv) $ python play_sounddevice.py
(venv) $ python play_tone_sounddevice.py
(venv) $ python play_wav_pydub.py
(venv) $ python play_pyaudio.py
```

To play MP3 and WMA files with `pydub`, create them from the sample file first, for example with `python convert_wav_to_mp3_pydub.py` and `ffmpeg -i myfile.wav myfile.wma`:

```console
(venv) $ python play_mp3_pydub.py
(venv) $ python play_wma_pydub.py
```

### Record Audio

Both scripts record three seconds from your default microphone and save the result as `output.wav`:

```console
(venv) $ python record_sounddevice.py
(venv) $ python record_pyaudio.py
```

### Save and Convert Audio

```console
(venv) $ python save_wavio.py
(venv) $ python convert_soundfile.py
(venv) $ python convert_wav_to_mp3_pydub.py
(venv) $ python convert_mp3_to_wav_pydub.py
```

### Libraries That Aren't in `requirements.txt`

`winsound` is part of the standard library on Windows only:

```console
> python play_winsound.py
> python beep_winsound.py
```

`playsound` and `simpleaudio` are no longer maintained, so install them separately if you want to try them. The `simpleaudio` example only works on Python 3.11 or older, and you shouldn't install `simpleaudio` in the same environment as `pydub` on Python 3.12 or later, because `pydub` would use it for playback and crash:

```console
(venv) $ python -m pip install playsound==1.2.2
(venv) $ python play_playsound.py
(venv) $ python -m pip install simpleaudio==1.0.4
(venv) $ python play_simpleaudio.py
```
