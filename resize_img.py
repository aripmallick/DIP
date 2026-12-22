from PIL import Image 

img=Image.open("D:\DIP\Young_girl.jpeg")

print("Total number of pixles of original image: ",img.size)

resize_image=img.resize((200,150))

#resize_image.save("resize_image.jpg")

resize_image.show()

print("image rezied successfully")