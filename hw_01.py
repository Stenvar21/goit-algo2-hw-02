from typing import List, Tuple


def find_min_max(arr: List[int]) -> Tuple[int, int]:

    # Базовий випадок №1 - якщо в масиві одне число, то воно є і мінімумом, і максимумом
    if len(arr) == 1:
        return arr[0], arr[0]

    # Базовий випадок №2 - якщо в масиві два числа, то порівнюємо їх
    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        else:
            return arr[1], arr[0]

    # Ділимо на дві частини
    mid = len(arr) // 2

    # Розпаковуємо результати рекурсивних викликів для лівої та правої частин
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # Знаходимо загальні мінімум та максимум
    if left_min < right_min:
        overall_min = left_min
    else:
        overall_min = right_min

    if left_max > right_max:
        overall_max = left_max
    else:
        overall_max = right_max

    return overall_min, overall_max


if __name__ == "__main__":
    arr = [3, 5, 1, 59, 84, 123, 8, 2, 7, 25, 41]
    min_val, max_val = find_min_max(arr)
    print(f"Minimum: {min_val}, Maximum: {max_val}")
