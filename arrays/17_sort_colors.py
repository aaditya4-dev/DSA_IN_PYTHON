"""
Problem: Sort Colors (Sort an Array of 0s, 1s, and 2s)

Given an array nums with n objects colored red, white, or blue (represented by
0, 1, and 2 respectively), sort them in-place so that objects of the same color
are adjacent, with the colors in the order 0, 1, and 2.

Examples:
    Input: nums = [2, 0, 2, 1, 1, 0]
    Output: [0, 0, 1, 1, 2, 2]

    Input: nums = [2, 0, 1]
    Output: [0, 1, 2]
"""


# Better Approach
# class Solution:
#     def sortColors(self, nums: list[int]) -> None:
#         count_0 = count_1 = count_2 = 0
#         for num in nums:
#             if num == 0:
#                 count_0 += 1
#             elif num == 1:
#                 count_1 += 1
#             else:
#                 count_2 += 1
#
#         for i in range(count_0):
#             nums[i] = 0
#         for i in range(count_0, count_0 + count_1):
#             nums[i] = 1
#         for i in range(count_0 + count_1, count_0 + count_1 + count_2):
#             nums[i] = 2


# Optimal Approach
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
