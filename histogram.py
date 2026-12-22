from PIL import Image
import matplotlib.pyplot as plt

# Open the image and convert it into grayscale
img = Image.open(r"D:\DIP\Young_girl.jpeg")

gray_img = img.convert("L")

# Calculate histogram
#histogram = img.histogram()

# Display grayscale image
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title("Grayscale Image")
plt.axis("off")

histogram = gray_img.histogram()
for intensity in range(256) :
    print(intensity, "\t\t", histogram)

total_pixel = sum(histogram)
print("Total number of pixel : ", total_pixel)

plt.subplot(1, 2, 2)
plt.plot(histogram)
plt.title("Image Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
# plt.xlim([0, 255])

plt.show()