"""
Problem: Linear Search

Given an array of integers nums and an integer target, find the smallest
index (0-based) where target appears in nums. If target is not found in the
array, return -1.

Examples:
    Input: nums = [2, 3, 4, 5, 3], target = 3
    Output: 1

    Input: nums = [2, -4, 4, 0, 10], target = 6
    Output: -1
"""


# Optimal Approach
class Solution:
    def linearSearch(self, nums: list[int], target: int) -> int:
        for i, num in enumerate(nums):
            if num == target:
                return i
        return -1
