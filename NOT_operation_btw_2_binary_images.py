from PIL import Image,ImageChops
import matplotlib.pyplot as plt

# Read two images and convert them into binary images
img1 = Image.open(r"D:\DIP\arithmetic.jpeg").convert("1")

# Perform OR operation
result = ImageChops.invert(img1)

# Display the images
plt.figure(figsize=(8, 4))

plt.subplot(1, 2, 1)
plt.imshow(img1, cmap='gray')
plt.title("Image 1")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result, cmap='gray')
plt.title("NOT Operation")
plt.axis("off")

plt.show()