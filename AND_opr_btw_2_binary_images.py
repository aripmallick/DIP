from PIL import Image,ImageChops
import matplotlib.pyplot as plt

# Read two images and convert them into binary images
img1 = Image.open(r"D:\DIP\arithmetic.jpeg").convert("1")

img2 = Image.open(r"D:\DIP\arith2.jpeg").convert("1")

# Check whether both images have the same dimensions
if img1.size != img2.size:
    print("Images must have the same size")

# Perform AND operation
result = ImageChops.logical_and(img1, img2)

# Display the images
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(img1, cmap='gray')
plt.title("Image 1")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(img2, cmap='gray')
plt.title("Image 2")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(result, cmap='gray')
plt.title("AND Operation")
plt.axis("off")

plt.show()