import multiprocessing
from typing import List


def partial_sum(numbers: List[int]) -> int:
    """Calculates the sum of a part of a list"""
    return sum(numbers)


if __name__ == "__main__":
    big_array = list(range(10_000_001))

    num_processes = 4
    chunk_size = len(big_array) // num_processes
    chunks = [
        big_array[i * chunk_size: (i + 1) * chunk_size]
        for i in range(num_processes)
    ]

    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.map(partial_sum, chunks)

    total = sum(results)
    print(f"Загальна сума: {total}")
