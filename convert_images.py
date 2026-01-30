import os
from PIL import Image

image_dir = '/home/ubuntu/visiq-academy/client/public/images'
extensions = ['.png', '.jpg', '.jpeg']

for filename in os.listdir(image_dir):
    name, ext = os.path.splitext(filename)
    if ext.lower() in extensions:
        filepath = os.path.join(image_dir, filename)
        try:
            with Image.open(filepath) as img:
                webp_path = os.path.join(image_dir, f"{name}.webp")
                img.save(webp_path, 'WEBP', quality=85)
                print(f"Converted: {filename} -> {name}.webp")
            os.remove(filepath)
            print(f"Deleted: {filename}")
        except Exception as e:
            print(f"Error converting {filename}: {e}")
