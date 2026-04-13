import multiprocessing
import os
from typing import List, Tuple


def search_in_file(file_path: str, search_text: str) -> List[Tuple[int, str]]:
    """Searches for text in a specific file and returns a list"""
    results = []
    try:
        if not os.path.exists(file_path):
            return [(0, f"Файл {file_path} не знайдено")]

        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                if search_text in line:
                    results.append((line_num, line.strip()))

        print(f"Пошук у файлі {file_path} завершено.")
    except Exception as e:
        print(f"Помилка при читанні {file_path}: {e}")

    return results


if __name__ == "__main__":
    files_to_search = ["file1.txt", "file2.txt", "file3.txt"]
    query = "Python"

    processes = []

    with multiprocessing.Pool(processes=len(files_to_search)) as pool:
        search_args = [(f, query) for f in files_to_search]
        all_results = pool.starmap(search_in_file, search_args)

    print("\n-- Результати пошуку --")
    for file_name, file_results in zip(files_to_search, all_results):
        print(f"\nФайл: {file_name}")
        if not file_results:
            print("Текст не знайдено.")
        else:
            for line_no, content in file_results:
                print(f"Рядок {line_no}: {content}")
