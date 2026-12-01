def solution(A):
    """Count the triples of distinct positions whose values form a triangle."""
    sides = sorted(A)
    count = 0

    for longest in range(2, len(sides)):
        left = 0
        right = longest - 1

        while left < right:
            if sides[left] + sides[right] > sides[longest]:
                # Every first side from left through right - 1 also works.
                count += right - left
                right -= 1
            else:
                left += 1

    return count


if __name__ == "__main__":
    assert solution([10, 2, 5, 1, 8, 12]) == 4
    assert solution([]) == 0
    assert solution([5, 5]) == 0
    assert solution([2, 3, 5]) == 0
    assert solution([3, 4, 5]) == 1
    assert solution([4, 4, 4, 4]) == 4
