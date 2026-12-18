"""
Problem: Missing Number

Given an array nums containing n distinct numbers in the range [0, n], return
the only number in the range that is missing from the array.

Examples:
    Input: nums = [3, 0, 1]
    Output: 2

    Input: nums = [0, 1]
    Output: 2

    Input: nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
    Output: 8
"""


# Brute Force Approach
# class Solution:
#     def missingNumber(self, nums: list[int]) -> int:
#         n = len(nums)
#         for i in range(n + 1):
#             found = False
#             for num in nums:
#                 if num == i:
#                     found = True
#                     break
#             if not found:
#                 return i
#         return -1


# Optimal Approach
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = 0
        for num in nums:
            actual_sum += num
        return expected_sum - actual_sum
