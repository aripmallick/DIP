from PIL import Image

# Open the image
image = Image.open("D:\DIP\Young_girl.jpeg")

# Horizontal flip
horizontal_flip = image.transpose(Image.FLIP_LEFT_RIGHT)

#horizontal_flip.save("horizontal_flip.jpg")

# Vertical flip
vertical_flip = image.transpose(Image.FLIP_TOP_BOTTOM)
#vertical_flip.save("vertical_flip.jpg")

# Display the images
horizontal_flip.show()
vertical_flip.show()

print("Image flipped horizontally and vertically successfully")