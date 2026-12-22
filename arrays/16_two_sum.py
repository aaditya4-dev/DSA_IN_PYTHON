"""
Problem: Two Sum

Given an array of integers nums and an integer target, return indices of the
two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may
not use the same element twice.

Examples:
    Input: nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]

    Input: nums = [3, 2, 4], target = 6
    Output: [1, 2]

    Input: nums = [3, 3], target = 6
    Output: [0, 1]
"""


# Brute Force Approach
# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         n = len(nums)
#         for i in range(n - 1):
#             for j in range(i + 1, n):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
#         return []


# Optimal Approach
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        return []
