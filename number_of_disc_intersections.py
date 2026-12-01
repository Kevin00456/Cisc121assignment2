def solution(A):
    """Count intersecting disc pairs, returning -1 when the count exceeds 10,000,000."""
    starts = sorted(i - radius for i, radius in enumerate(A))
    ends = sorted(i + radius for i, radius in enumerate(A))
    closed = 0
    pairs = 0

    for opened, start in enumerate(starts):
        # A disc ending exactly at this start still touches the new disc.
        while ends[closed] < start:
            closed += 1

        pairs += opened - closed
        if pairs > 10_000_000:
            return -1

    return pairs


if __name__ == "__main__":
    assert solution([1, 5, 2, 1, 4, 0]) == 11
    assert solution([]) == 0
    assert solution([0]) == 0
    assert solution([0, 0, 0]) == 0
    assert solution([1, 0]) == 1
    assert solution([2_147_483_647, 0, 0]) == 2
    assert solution([5000] * 5000) == -1
