from PIL import Image
import os
import shutil


input_dir = "input_images"
output_dir = "output_images"
os.makedirs(output_dir, exist_ok=True)

def main():
    for dir_path, dirnames, filenames in os.walk(input_dir):
        print(dir_path)
        for file in filenames:
            print(f"Processing file: {file}")
            if not file.lower().endswith(('.png', '.jpg', '.jpeg')):
                os.makedirs(os.path.join(output_dir, dir_path), exist_ok=True)
                shutil.copy(os.path.join(dir_path, file), os.path.join(output_dir, dir_path))
            else:
                with Image.open(os.path.join(dir_path, file)) as img:
                    exif_data = img.info.get('exif')
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGB")
                    output_path = os.path.join(output_dir, dir_path, file.rsplit('.', 1)[0] + ".jpeg")
                    os.makedirs(os.path.join(output_dir, dir_path), exist_ok=True)
                    if exif_data:
                        img.save(output_path, "JPEG", exif=exif_data, quality=85)
                    else:
                        img.save(output_path, "JPEG", quality=85)

if __name__ == "__main__":
    main()

