"""
Problem: Move Zeroes

Given an integer array nums, move all 0's to the end of it while maintaining
the relative order of the non-zero elements.

Note that you must do this in-place without making a copy of the array.

Examples:
    Input: nums = [0, 1, 0, 3, 12]
    Output: [1, 3, 12, 0, 0]

    Input: nums = [0]
    Output: [0]
"""


# Brute Force Approach
# class Solution:
#     def moveZeroes(self, nums: list[int]) -> None:
#         temp = [num for num in nums if num != 0]
#
#         for i in range(len(temp)):
#             nums[i] = temp[i]
#
#         for i in range(len(temp), len(nums)):
#             nums[i] = 0


# Optimal Approach
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
