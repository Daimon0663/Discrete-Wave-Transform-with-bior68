import matplotlib.pyplot as plt
import numpy as np

import pywt

# Load image
original = pywt.data.camera()

# Wavelet transform of image, and plot approximation and details
titles = ['Approximation', 'Better Approximation', 'Original']
coeffs2 = pywt.dwt2(original, 'bior6.8')
LL, (LH, HL, HH) = coeffs2
coeffs21 = pywt.dwt2(LL, 'bior6.8')
LL2, (LH2, HL2, HH2) = coeffs21
LL3 = pywt.idwt2(coeffs21, 'bior6.8')
LL4 = pywt.idwt2(coeffs2, 'bior6.8')
fig = plt.figure(figsize=(12, 3))
for i, a in enumerate([LL2, LL3, LL4]):
    ax = fig.add_subplot(1, 3, i + 1)
    ax.imshow(a, interpolation="nearest", cmap=plt.cm.gray)
    ax.set_title(titles[i], fontsize=10)


fig.tight_layout()
plt.show()