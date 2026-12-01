def solution(A):
    """Return 1 if three entries can form a triangle, or 0 otherwise."""
    sides = sorted(A)

    for i in range(2, len(sides)):
        # The two preceding sides give the largest possible sum for this side.
        if sides[i - 2] + sides[i - 1] > sides[i]:
            return 1

    return 0


if __name__ == "__main__":
    assert solution([10, 2, 5, 1, 8, 20]) == 1
    assert solution([10, 50, 5, 1]) == 0
    assert solution([1, 2, 3]) == 0
    assert solution([]) == 0
    assert solution([-2, 0, 2]) == 0
    assert solution([4, 4, 4]) == 1
