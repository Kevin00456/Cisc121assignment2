# CISC 121 Assignment Two

## Problem 1 — Max Product of Three

**Problem source:** [Codility — Max Product of Three](https://app.codility.com/programmers/lessons/6-sorting/max_product_of_three/)

Find the largest product of three entries at different positions in a list of integers.

**Python file:** [`max_product_of_three.py`](max_product_of_three.py)

**Example:** `solution([-10, -8, 1, 2, 5])` returns `400`.

**Approach:** Sort the list. Compare the product of the three largest values with the product of the two smallest and the largest. Two negative values can make the second product larger.

**Complexity:** O(N log N) time and O(N) additional space.

## Problem 2 — Triangle

**Problem source:** [Codility — Triangle](https://app.codility.com/programmers/lessons/6-sorting/triangle/)

Return 1 if three entries can be the side lengths of a triangle. Otherwise, return 0.

**Python file:** [`triangle.py`](triangle.py)

**Example:** `solution([2, 3, 5])` returns `0`.

**Approach:** Sort the list and check consecutive groups of three. For each longest side, the two entries just before it give the largest available sum. Their sum must be strictly greater than the longest side.

**Complexity:** O(N log N) time and O(N) additional space.

## Problem 3 — Min Abs Sum of Two

**Problem source:** [Codility — Min Abs Sum of Two](https://app.codility.com/programmers/lessons/15-caterpillar_method/min_abs_sum_of_two/)

Find the smallest absolute value of a sum of two entries. The same position can be used twice.

**Python file:** [`min_abs_sum_of_two.py`](min_abs_sum_of_two.py)

**Example:** `solution([2, 9])` returns `4`.

**Approach:** Sort the list and start a pointer at each end. Keep the smallest absolute sum seen. Move the left pointer right when the sum is negative and the right pointer left when it is positive. Check the pair when the pointers meet, and return early if the sum reaches zero.

**Complexity:** O(N log N) time and O(N) additional space.

## Problem 4 — Count Triangles

**Problem source:** [Codility — Count Triangles](https://app.codility.com/programmers/lessons/15-caterpillar_method/count_triangles/)

Count the groups of three different positions whose side lengths form a triangle.

**Python file:** [`count_triangles.py`](count_triangles.py)

**Example:** `solution([4, 4, 4, 4])` returns `4`.

**Approach:** Sort the sides and fix a longest side. Use left and right pointers for the two shorter sides. When their sum exceeds the longest side, all first sides from left through right − 1 work. Add right − left to the count and move right inward. Otherwise, move left inward.

**Complexity:** O(N²) time and O(N) additional space.

## Problem 5 — Number of Disc Intersections

**Problem source:** [Codility — Number of Disc Intersections](https://app.codility.com/programmers/lessons/6-sorting/number_of_disc_intersections/)

Each disc is centred at its index and has the radius stored at that index. Count pairs that overlap or touch. Return −1 if the count exceeds 10,000,000.

**Python file:** [`number_of_disc_intersections.py`](number_of_disc_intersections.py)

**Example:** `solution([1, 5, 2, 1, 4, 0])` returns `11`.

**Approach:** Sort the discs’ start and end positions separately. At each start, count how many earlier discs are still open and add that many pairs. A disc whose end equals the current start is still open because the borders touch.

**Complexity:** O(N log N) time and O(N) additional space.

## AI Assistance

ChatGPT helped write the pseudocode, Python solutions, example tests, and explanations for all five problems.
