import numpy as np
import wavio

fs = 44100  # Sample rate
seconds = 1  # Duration of the tone

# Generate a one-second 440 Hz tone as 16-bit samples
t = np.linspace(0, seconds, seconds * fs, False)
my_np_array = (np.sin(440 * t * 2 * np.pi) * (2**15 - 1)).astype(np.int16)

wavio.write("myfile.wav", my_np_array, fs, sampwidth=2)
