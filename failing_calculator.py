def average_ratios(numbers):
    """Calculate the average of 100/x for each non-zero x in numbers."""
    if not isinstance(numbers, list):
        raise TypeError("numbers must be a list")

    if not numbers:
        raise ValueError("numbers must not be empty")

    ratios = []
    for n in numbers:
        if n == 0:
            # Skip zero values to avoid ZeroDivisionError
            continue
        ratios.append(100 / n)

    if not ratios:
        raise ValueError("numbers contains only zeros")

    return sum(ratios) / len(ratios)


if __name__ == "__main__":
    print(average_ratios([10, 5, 0]))
