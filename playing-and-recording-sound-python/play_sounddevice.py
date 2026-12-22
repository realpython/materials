import sounddevice as sd
import soundfile as sf

filename = "myfile.wav"
# Extract data and sampling rate from file
data, fs = sf.read(filename, dtype="float32")
sd.play(data, fs)
sd.wait()  # Wait until file is done playing
