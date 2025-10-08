from PIL import Image

jpg_image = Image.open("input.jpg")

jpg_image.save("output.png", "PNG")

print("JPG successfully converted to PNG!")
