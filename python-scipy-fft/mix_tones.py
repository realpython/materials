import numpy as np
from matplotlib import pyplot as plt
from scipy.io.wavfile import write

from sine_wave import DURATION, SAMPLE_RATE, generate_sine_wave


def generate_noisy_tone():
    _, nice_tone = generate_sine_wave(400, SAMPLE_RATE, DURATION)
    _, noise_tone = generate_sine_wave(4000, SAMPLE_RATE, DURATION)
    noise_tone = noise_tone * 0.3

    mixed_tone = nice_tone + noise_tone

    normalized_tone = np.int16((mixed_tone / mixed_tone.max()) * 32767)
    return normalized_tone


if __name__ == "__main__":
    normalized_tone = generate_noisy_tone()

    plt.plot(normalized_tone[:1000])
    plt.show()

    # Remember SAMPLE_RATE = 44100 Hz is our playback rate
    write("mysinewave.wav", SAMPLE_RATE, normalized_tone)
