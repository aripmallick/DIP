import cv2

# Read the image
image = cv2.imread("D:\DIP\Young_girl.jpeg")

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
    exit()

# Crop the image
# Format: image[y1:y2, x1:x2]
cropped = image[100:400, 150:450]

# Display original and cropped images
cv2.imshow("Original Image", image)
cv2.imshow("Cropped Image", cropped)

# Save the cropped image
cv2.imwrite("cropped_image.jpg", cropped)

cv2.waitKey(0)

