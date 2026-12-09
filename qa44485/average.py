def average(numbers):
    """Return the average of a list of numbers."""
    total = 0
    for n in numbers:
        total += n
    # BUG: divides by one more than the number of items
    return total / (len(numbers) + 1)


if __name__ == "__main__":
    print(average([2, 4, 6]))  # expected 4.0
