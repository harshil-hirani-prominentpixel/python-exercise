import os
from PIL import Image

for file in os.listdir("."):
    if file.endswith(".jpg"):
        img = Image.open(file)
        new_name = file.replace(".jpg", ".png")
        img.save(new_name, "PNG")
        print(f'Converted : {file} => {new_name}')