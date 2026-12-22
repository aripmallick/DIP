from PIL import Image 

img=Image.open("D:\DIP\Young_girl.jpeg")


cropped_image=img.crop((50,50,300,300))

#resize_image.save("resize_image.jpg")

cropped_image.show()

print("Image cropped successfully")