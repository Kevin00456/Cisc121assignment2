def solution(A):
    """Return the smallest absolute sum of two entries, allowing the same index twice."""
    numbers = sorted(A)
    left = 0
    right = len(numbers) - 1
    best = abs(numbers[left] + numbers[right])

    # Include the pair where both pointers reach the same entry.
    while left <= right:
        total = numbers[left] + numbers[right]
        best = min(best, abs(total))

        if total == 0:
            return 0
        if total < 0:
            left += 1
        else:
            right -= 1

    return best


if __name__ == "__main__":
    assert solution([1, 4, -3]) == 1
    assert solution([-8, 4, 5, -10, 3]) == 3
    assert solution([-7]) == 14
    assert solution([2, 9]) == 4
    assert solution([-8, -2]) == 4
    assert solution([-6, 2, 6]) == 0
