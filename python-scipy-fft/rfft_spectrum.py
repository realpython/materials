import numpy as np
from matplotlib import pyplot as plt
from scipy.fft import rfft, rfftfreq

from mix_tones import generate_noisy_tone
from sine_wave import DURATION, SAMPLE_RATE

normalized_tone = generate_noisy_tone()
N = SAMPLE_RATE * DURATION

# Note the extra "r" at the front
yf = rfft(normalized_tone)
xf = rfftfreq(N, 1 / SAMPLE_RATE)

plt.plot(xf, np.abs(yf))
plt.show()
