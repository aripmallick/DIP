
from PIL import Image, ImageFilter
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read grayscale image
img = Image.open(r"D:\DIP\Young_girl.jpeg").convert("L")

# Step 2: Convert image into NumPy array
img_array = np.array(img)

# Step 3: Generate Gaussian noise
mean = 0
sigma = 10
noise = np.random.normal(mean, sigma, img_array.shape)

# Step 4: Add Gaussian noise
noisy_array = img_array + noise

# Step 5: Clip pixel values between 0 and 255
noisy_array = np.clip(noisy_array, 0, 255)

# Step 6: Convert noisy array into image
noisy_img = Image.fromarray(noisy_array.astype(np.uint8))

# Step 7: Apply 3x3 Mean Filter
mean_filtered = noisy_img.filter(
    ImageFilter.Kernel(
        size=(3, 3),
        kernel=[1, 1, 1,
                1, 1, 1,
                1, 1, 1],
        scale=9
    )
)

# Step 8: Display images and histograms
plt.figure(figsize=(14, 8))

# Original Image
plt.subplot(2, 3, 1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis("off")

# Original Histogram
plt.subplot(2, 3, 4)
plt.hist(img_array.ravel(), bins=256, range=(0, 256),
         color='black')
plt.title("Original Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Gaussian Noisy Image
plt.subplot(2, 3, 2)
plt.imshow(noisy_img, cmap='gray')
plt.title("Gaussian Noisy Image")
plt.axis("off")

# Noisy Histogram
plt.subplot(2, 3, 5)
plt.hist(np.array(noisy_img).ravel(), bins=256,
         range=(0, 256), color='red')
plt.title("Gaussian Noisy Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Mean Filtered Image
plt.subplot(2, 3, 3)
plt.imshow(mean_filtered, cmap='gray')
plt.title("Mean Filtered Image")
plt.axis("off")

# Mean Filtered Histogram
plt.subplot(2, 3, 6)
plt.hist(np.array(mean_filtered).ravel(), bins=256,
         range=(0, 256), color='blue')
plt.title("Mean Filtered Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Adjust layout
plt.tight_layout()

# Show all outputs
plt.show()
