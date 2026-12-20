"""
Problem: Single Number

Given a non-empty array of integers nums, every element appears twice except
for one. Find that single one.

Examples:
    Input: nums = [2, 2, 1]
    Output: 1

    Input: nums = [4, 1, 2, 1, 2]
    Output: 4

    Input: nums = [1]
    Output: 1
"""


# Brute Force Approach
# class Solution:
#     def singleNumber(self, nums: list[int]) -> int:
#         for num in nums:
#             count = 0
#             for candidate in nums:
#                 if candidate == num:
#                     count += 1
#             if count == 1:
#                 return num
#         return -1


# Optimal Approach
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        xor_val = 0
        for num in nums:
            xor_val ^= num
        return xor_val
