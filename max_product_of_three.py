def solution(A):
    """Return the largest product of three values from distinct positions in A."""
    numbers = sorted(A)

    # The three largest values are one possible combination.
    top_three = numbers[-3] * numbers[-2] * numbers[-1]

    # Two negative values can produce a larger positive product.
    two_smallest = numbers[0] * numbers[1] * numbers[-1]

    return max(top_three, two_smallest)


# Example test cases.
if __name__ == "__main__":
    assert solution([-3, 1, 2, -2, 5, 6]) == 60
    assert solution([-10, -8, 1, 2, 5]) == 400
    assert solution([-5, -4, -3, -2]) == -24
    assert solution([-2, 0, 4]) == 0
    assert solution([3, 3, 3]) == 27
