import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([2, 1, 2, 0], [0, 1, 2, 2]),
    ],
)
def test_bubble_sort_sorts_in_place_and_returns_same_list(values, expected):
    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected