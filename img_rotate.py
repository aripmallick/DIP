from PIL import Image 

img=Image.open("D:\DIP\Young_girl.jpeg")

rotated=img.rotate(-80)

#rotated.save("resize_image.jpg")

rotated.show()

print("image rotate successfully")