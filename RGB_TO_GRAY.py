from PIL import Image

# Open RGB image
img = Image.open(r"D:\DIP\veg.jpeg")

# Convert RGB image to grayscale
gray_img = img.convert("L")

# Display grayscale image
gray_img.show()

# Save grayscale image
#gray_img.save("gray_image.jpg")
