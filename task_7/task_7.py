import multiprocessing
import math
import time
from functools import reduce
from operator import mul
import sys

# Збільшуємо ліміт для конвертації великих чисел у рядки (наприклад, до 300 000 знаків) [Зроблено тому що виникла помилка ValueError: Exceeds the limit (4300 digits) for integer string conversion; use sys.set_int_max_str_digits() to increase the limit]
sys.set_int_max_str_digits(300000)


def partial_factorial(start: int, end: int) -> int:
    """Calculates the product of numbers in a range"""
    if start > end:
        return 1
    return math.prod(range(start, end + 1))


if __name__ == "__main__":
    number = 50000
    num_processes = multiprocessing.cpu_count()

    print(f"Обчислення факторіала {number}! на {num_processes} ядрах...")

    chunk_size = number // num_processes
    ranges = []
    for i in range(num_processes):
        start = i * chunk_size + 1
        end = (i + 1) * chunk_size if i < num_processes - 1 else number
        ranges.append((start, end))

    start_time = time.time()

    with multiprocessing.Pool(processes=num_processes) as pool:
        partial_results = pool.starmap(partial_factorial, ranges)

    result = reduce(mul, partial_results)

    end_time = time.time()

    result_str = str(result)
    print(f"Обчислення завершено за {end_time - start_time:.4f} сек.")
    print(f"Кількість знаків у числі: {len(result_str)}")
    print(f"Перші 20 знаків: {result_str[:20]}...")
