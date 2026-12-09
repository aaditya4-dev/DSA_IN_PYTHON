"""
Problem: Check if Array Is Sorted and Rotated

Given an array nums, return True if the array was originally sorted in
non-decreasing order, then rotated some number of positions (including zero).
Otherwise, return False.

There may be duplicates in the original array.

Examples:
    Input: nums = [3, 4, 5, 1, 2]
    Output: True

    Input: nums = [2, 1, 3, 4]
    Output: False

    Input: nums = [1, 2, 3]
    Output: True
"""


# Optimal Approach
class Solution:
    def check(self, nums: list[int]) -> bool:
        cnt = 0
        n = len(nums)

        for i in range(1, n):
            if nums[i] < nums[i - 1]:
                cnt += 1

        if n > 0 and nums[-1] > nums[0]:
            cnt += 1

        return cnt <= 1
