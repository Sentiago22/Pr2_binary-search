import sys
import random

ARRAY_SIZE = 100


def generate_sorted_array(size: int):
    # Tạo mảng số ngẫu nhiên, ví dụ từ 0 đến 999
    data = [random.randint(0, 999) for _ in range(size)]
    data.sort()
    return data


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_value = arr[mid]

        if mid_value == target:
            return mid
        elif mid_value < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def main():
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) < 2:
        print("Usage: python search_app.py <target_number>")
        sys.exit(1)

    try:
        target = int(sys.argv[1])
    except ValueError:
        print("Error: target_number must be an integer")
        sys.exit(1)

    # Tạo mảng 100 số ngẫu nhiên và sắp xếp tăng dần
    arr = generate_sorted_array(ARRAY_SIZE)

    print("Generated sorted array (first 20 elements shown):")
    print(arr[:20], "...")
    print(f"Array size: {len(arr)}")
    print(f"Target to find: {target}")

    index = binary_search(arr, target)

    if index == -1:
        print("Result: -1 (value not found in array)")
    else:
        print(f"Result: value found at index {index}, arr[{index}] = {arr[index]}")


if __name__ == "__main__":
    main()
