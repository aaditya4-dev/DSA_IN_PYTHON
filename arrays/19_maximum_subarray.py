"""
Problem: Maximum Subarray

Given an integer array nums, find the contiguous subarray (containing at least
one number) with the largest sum, and return its sum.

Examples:
    Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Output: 6

    Input: nums = [1]
    Output: 1

    Input: nums = [5, 4, -1, 7, 8]
    Output: 23
"""


# Brute Force Approach
# class Solution:
#     def maxSubArray(self, nums: list[int]) -> int:
#         n = len(nums)
#         max_sum = nums[0]
#
#         for i in range(n):
#             for j in range(i, n):
#                 curr_sum = 0
#                 for k in range(i, j + 1):
#                     curr_sum += nums[k]
#                 if curr_sum > max_sum:
#                     max_sum = curr_sum
#
#         return max_sum


# Better Approach
# class Solution:
#     def maxSubArray(self, nums: list[int]) -> int:
#         n = len(nums)
#         max_sum = nums[0]
#
#         for i in range(n):
#             curr_sum = 0
#             for j in range(i, n):
#                 curr_sum += nums[j]
#                 if curr_sum > max_sum:
#                     max_sum = curr_sum
#
#         return max_sum


# Optimal Approach (Kadane's Algorithm)
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum = 0
        max_sum = nums[0]

        for num in nums:
            curr_sum += num
            if curr_sum > max_sum:
                max_sum = curr_sum
            if curr_sum < 0:
                curr_sum = 0

        return max_sum
