"""
Problem: Check if Array is Sorted

Given an array of integers nums, return True if the array is sorted in
non-decreasing order, otherwise return False.

Examples:
    Input: nums = [1, 2, 3, 4, 5]
    Output: True

    Input: nums = [1, 2, 1, 3, 4]
    Output: False
"""


# Recursive Approach (from source file)
class Solution:
    def isSorted(self, nums: list[int]) -> bool:
        def check(i: int) -> bool:
            if i >= len(nums):
                return True
            if nums[i] < nums[i - 1]:
                return False
            return check(i + 1)

        return check(1)
