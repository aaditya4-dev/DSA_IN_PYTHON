"""
Problem: Max Consecutive Ones

Given a binary array nums, return the maximum number of consecutive 1's in
the array.

Examples:
    Input: nums = [1, 1, 0, 1, 1, 1]
    Output: 3

    Input: nums = [1, 0, 1, 1, 0, 1]
    Output: 2
"""


# Optimal Approach
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        max_count = 0

        for num in nums:
            if num == 1:
                count += 1
                if count > max_count:
                    max_count = count
            else:
                count = 0

        return max_count
