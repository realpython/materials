import numpy as np
from matplotlib import pyplot as plt
from scipy.fft import fft, fftfreq

from mix_tones import generate_noisy_tone
from sine_wave import DURATION, SAMPLE_RATE

normalized_tone = generate_noisy_tone()

# Number of samples in normalized_tone
N = SAMPLE_RATE * DURATION

yf = fft(normalized_tone)
xf = fftfreq(N, 1 / SAMPLE_RATE)

plt.plot(xf, np.abs(yf))
plt.show()
