import threading
import requests
from typing import List


def download_file(url: str, filename: str) -> None:
    """Downloads a file from the specified URL"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Файл {filename} успішно завантажено.")
    except Exception as e:
        print(f"Помилка при завантаженні {filename}: {e}")


if __name__ == "__main__":
    urls = [
        ("https://docs.python.org/3/_static/py.png", "logo1.png"),
        ("https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png", "logo2.png")
    ]

    threads: List[threading.Thread] = []
    for url, name in urls:
        t = threading.Thread(target=download_file, args=(url, name))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    print("Всі завантаження завершено.")
