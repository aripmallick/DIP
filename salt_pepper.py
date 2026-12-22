
from PIL import Image, ImageFilter
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read the original image in grayscale
img = Image.open(
    r"D:\DIP\Young_girl.jpeg"
).convert("L")

# Convert image into NumPy array
img_array = np.array(img)

# Step 2: Create a copy of the original image
noisy_array = img_array.copy()

# Step 3: Set noise ratio
noise_ratio = 0.05

# Generate random matrix
random_matrix = np.random.random(img_array.shape)

# Step 4: Add salt noise (white pixels)
noisy_array[
    random_matrix < noise_ratio / 2
] = 255

# Step 5: Add pepper noise (black pixels)
noisy_array[
    random_matrix > 1 - noise_ratio / 2
] = 0

# Step 6: Convert noisy array into image
noisy_img = Image.fromarray(noisy_array)

# Step 7: Apply median filter
filtered_img = noisy_img.filter(
    ImageFilter.MedianFilter(size=3)
)

# Step 8: Convert filtered image into array
filtered_array = np.array(filtered_img)

# Step 9: Calculate histograms
original_hist = img.histogram()
noisy_hist = noisy_img.histogram()
filtered_hist = filtered_img.histogram()

# Step 10: Display images and histograms
plt.figure(figsize=(12, 10))

# Original image
plt.subplot(3, 2, 1)
plt.imshow(img, cmap="gray")
plt.title("Original Image")
plt.axis("off")

# Original histogram
plt.subplot(3, 2, 2)
plt.plot(original_hist)
plt.title("Original Image Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Noisy image
plt.subplot(3, 2, 3)
plt.imshow(noisy_img, cmap="gray")
plt.title("Salt and Pepper Noisy Image")
plt.axis("off")

# Noisy histogram
plt.subplot(3, 2, 4)
plt.plot(noisy_hist)
plt.title("Noisy Image Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Filtered image
plt.subplot(3, 2, 5)
plt.imshow(filtered_img, cmap="gray")
plt.title("Median Filtered Image")
plt.axis("off")

# Filtered histogram
plt.subplot(3, 2, 6)
plt.plot(filtered_hist)
plt.title("Filtered Image Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

# Adjust layout
plt.tight_layout()

# Display all results
plt.show()
