from PIL import Image

#1. Open the images

img=Image.open("D:\DIP\Young_girl.jpeg")

width,height=img.size

total_pixel=width*height

print("Width: ",width)
print("Height: ",height)
print("Total number of pixels: ",total_pixel)