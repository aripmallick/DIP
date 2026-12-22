from PIL import Image

# Open RGB image
img = Image.open(r"D:\DIP\veg.jpeg")

# Convert RGB image to grayscale
gray_img = img.convert("L")

# Set threshold value
threshold = 130

# Convert grayscale image to binary image
binary_img = gray_img.point(lambda x: 255 if x > threshold else 0)

# Display binary image
binary_img.show()

# Save binary image
#binary_img.save("binary_image.jpg")
