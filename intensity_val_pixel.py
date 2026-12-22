
from PIL import Image
import numpy as np

# Open image and convert to grayscale
img = Image.open("D:\DIP\Young_girl.jpeg")

# Convert image into NumPy array
pixels = np.array(img)

# Print intensity values of all pixels
print(pixels)