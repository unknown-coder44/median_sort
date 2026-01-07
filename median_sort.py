def selection_sort(nums):
    n = len(nums)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_i]:
                min_i = j
        nums[i], nums[min_i] = nums[min_i], nums[i]


def sort_and_find_median(numbers):
    if not numbers:
        raise ValueError("Input list is empty")

    selection_sort(numbers)

    n = len(numbers)
    mid = n // 2

    if n % 2 == 0:
        return (numbers[mid - 1] + numbers[mid]) / 2
    return numbers[mid]


def parse_numbers(text):
    text = text.replace(",", " ")
    parts = [p for p in text.split() if p.strip()]
    return [float(p) for p in parts]


def main():
    print("Enter numbers separated by spaces or commas (example: 3 1 9 2).")
    raw = input("Numbers: ").strip()


    if not raw:
        tests = [[3, 1, 9, 2], [5, 2, 1], [10], [7, 7, 7, 7]]
        print("\nNo input given, running test cases...\n")
        for arr in tests:
            nums = [float(x) for x in arr]
            median = sort_and_find_median(nums)
            print(f"{arr} -> sorted: {nums} -> median: {median}")
        return

    nums = parse_numbers(raw)
    median = sort_and_find_median(nums)

    print(f"\nSorted: {nums}")
    print(f"Median: {median}")


if __name__ == "__main__":
    main()
