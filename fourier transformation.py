import cv2
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read image in grayscale
img = cv2.imread(
    r"G. Pujitha.jpeg", 0
)

if img is None:
    raise FileNotFoundError("Image not found")

# Step 2: Apply Fourier Transform
dft = cv2.dft(
    np.float32(img),
    flags=cv2.DFT_COMPLEX_OUTPUT
)

# Step 3: Shift zero frequency to center
dft_shift = np.fft.fftshift(dft)

# Step 4: Calculate magnitude spectrum
magnitude = cv2.magnitude(
    dft_shift[:, :, 0],
    dft_shift[:, :, 1]
)

# Log transformation
magnitude_spectrum = 20 * np.log(magnitude + 1)

# Step 5: Create Low-Pass and High-Pass Filters
rows, cols = img.shape

crow = rows // 2
ccol = cols // 2

# Create mask
mask = np.zeros((rows, cols, 2), np.uint8)

# Cutoff radius
r = 40

# Low-pass filter
cv2.circle(mask, (ccol, crow), r, (1, 1), -1)

# Step 6: Apply Low-Pass Filter
low_pass = dft_shift * mask

# Step 7: Apply High-Pass Filter
high_pass = dft_shift * (1 - mask)

# Step 8: Inverse Fourier Transform
low_ishift = np.fft.ifftshift(low_pass)
low_img = cv2.idft(
    low_ishift,
    flags=cv2.DFT_SCALE | cv2.DFT_REAL_OUTPUT
)

high_ishift = np.fft.ifftshift(high_pass)
high_img = cv2.idft(
    high_ishift,
    flags=cv2.DFT_SCALE | cv2.DFT_REAL_OUTPUT
)

# Step 9: Calculate magnitude of filtered images
low_img = np.abs(low_img)
high_img = np.abs(high_img)

# Normalize images for display
low_img = cv2.normalize(
    low_img, None, 0, 255, cv2.NORM_MINMAX
).astype(np.uint8)

high_img = cv2.normalize(
    high_img, None, 0, 255, cv2.NORM_MINMAX
).astype(np.uint8)

# Step 10: Display all results
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(magnitude_spectrum, cmap='gray')
plt.title("Fourier Spectrum")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(mask[:, :, 0], cmap='gray')
plt.title("Low-Pass Filter Mask")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(low_img, cmap='gray')
plt.title("Low-Pass Filtered Image")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(1 - mask[:, :, 0], cmap='gray')
plt.title("High-Pass Filter Mask")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(high_img, cmap='gray')
plt.title("High-Pass Filtered Image")
plt.axis("off")

plt.tight_layout()
plt.show()