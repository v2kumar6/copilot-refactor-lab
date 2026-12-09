## a basic bubble sort function

# This bubble_sort function has been refactored.
def bubble_sort(arr):
    """Sort a list in place using bubble sort and return the same list."""
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for j in range(end):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


# This sum_of_squares function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the values in numbers."""
    return sum(number * number for number in numbers)

