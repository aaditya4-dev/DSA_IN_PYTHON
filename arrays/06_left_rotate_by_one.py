"""
Problem: Left Rotate the Array by One Place

Given an integer array nums, rotate the array to the left by one position
in-place.

Examples:
    Input: nums = [1, 2, 3, 4, 5]
    Output: [2, 3, 4, 5, 1]

    Input: nums = [-1, 0, 3, 6]
    Output: [0, 3, 6, -1]
"""


# Optimal Approach
class Solution:
    def rotateArrayByOne(self, nums: list[int]) -> list[int]:
        if len(nums) <= 1:
            return nums

        temp = nums[0]
        for i in range(1, len(nums)):
            nums[i - 1] = nums[i]
        nums[-1] = temp

        return nums
