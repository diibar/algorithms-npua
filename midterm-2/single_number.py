def find_single_number(numbers):
    result = 0
    for number in numbers:
        result ^= number
    return result

def find_repeated_number(numbers):
    minimum = min(numbers)
    width = (max(numbers) - minimum).bit_length()
    n = len(numbers)
    for bit in range(width - 1, -1, -1):
        mask = 1 << bit
        group_start = 0

        while group_start < n:
            prefix = (numbers[group_start] - minimum) >> (bit + 1)
            group_end = group_start + 1
            while group_end < n:
                if (numbers[group_end] - minimum) >> (bit + 1) != prefix:
                    break
                group_end += 1
            zero_position = group_start
            for index in range(group_start, group_end):
                if ((numbers[index] - minimum) & mask) == 0:
                    numbers[zero_position], numbers[index] = (
                        numbers[index], numbers[zero_position]
                    )
                    zero_position += 1
            group_start = group_end

    for index in range(1, n):
        if numbers[index] == numbers[index - 1]:
            return numbers[index]
    raise ValueError("Ցուցակում կրկնվող թիվ չկա։")

if __name__ == "__main__":
    print("Մի անգամ հանդիպող թիվը՝", find_single_number([1, 5, 6, 8, 1, 6, 5]))
    print("Երկու անգամ հանդիպող թիվը՝", find_repeated_number([1, 5, 6, 8, 5]))