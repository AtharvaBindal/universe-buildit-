from PIL import Image
import os

# The files you want to resize
files = ['cursor-arrow.png', 'cursor-pointer.png']

for filename in files:
    if os.path.exists(filename):
        with Image.open(filename) as img:
            # Resize to 32x32 using NEAREST to preserve pixel art sharpness
            new_img = img.resize((32, 32), Image.Resampling.NEAREST)
            new_img.save(filename)
            print(f"Success: {filename} resized to 32x32")
    else:
        print(f"Error: {filename} not found in this folder.")