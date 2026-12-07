"""
Problem: Largest Element in an Array

Given an array of integers `nums`, find and return the largest element present
in the array.

Examples:
    Input: nums = [2, 5, 1, 3, 0]
    Output: 5

    Input: nums = [8, 10, 5, 7, 9]
    Output: 10

    Input: nums = [-10, -3, -25, -1]
    Output: -1

Constraints:
    - 1 <= len(nums) <= 10^5
    - Elements may be positive, zero, or negative integers.
"""

from collections.abc import Sequence


# Optimal Approach
def largest_element(nums: Sequence[int]) -> int:
    """Return the largest element in the array."""
    if not nums:
        raise ValueError("Input sequence must contain at least one element.")

    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest


if __name__ == "__main__":
    sample_cases: list[tuple[list[int], int]] = [
        ([2, 5, 1, 3, 0], 5),
        ([8, 10, 5, 7, 9], 10),
        ([-10, -3, -25, -1], -1),
        ([42], 42),
    ]

    for arr, expected in sample_cases:
        result = largest_element(arr)
        assert result == expected, f"Expected {expected} for {arr}, got {result}"
        print(f"Input: {arr} -> Largest: {result}")
