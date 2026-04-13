import concurrent.futures
from PIL import Image, ImageFilter
import os


def process_image(img_path: str) -> str:
    """Applies a filter to the image and resizes it."""
    if not os.path.exists(img_path):
        return f"Файл {img_path} не знайдено."

    with Image.open(img_path) as img:
        img = img.convert("L")
        img = img.filter(ImageFilter.BLUR)
        new_name = f"processed_{img_path}"
        img.save(new_name)
    return f"Зображення {img_path} оброблено."


if __name__ == "__main__":
    images = ["logo1.png", "logo2.png"]

    with concurrent.futures.ProcessPoolExecutor() as executor:
        results = list(executor.map(process_image, images))

    for res in results:
        print(res)
