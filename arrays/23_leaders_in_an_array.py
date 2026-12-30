"""
Problem: Leaders in an Array

Given an integer array nums, return a list of all the leaders in the array.

A leader in an array is an element whose value is greater than or equal to all
the elements to its right side in the array. The rightmost element is always a
leader.

Examples:
    Input: nums = [16, 17, 4, 3, 5, 2]
    Output: [17, 5, 2]

    Input: nums = [10, 22, 12, 3, 0, 6]
    Output: [22, 12, 6]
"""


# Brute Force Approach
# class Solution:
#     def leaders(self, nums: list[int]) -> list[int]:
#         if not nums:
#             return []
#
#         result: list[int] = []
#         n = len(nums)
#
#         for i in range(n - 1):
#             is_leader = True
#             for j in range(i + 1, n):
#                 if nums[j] > nums[i]:
#                     is_leader = False
#                     break
#             if is_leader:
#                 result.append(nums[i])
#
#         result.append(nums[-1])
#         return result


# Optimal Approach
class Solution:
    def leaders(self, nums: list[int]) -> list[int]:
        if not nums:
            return []

        max_right = nums[-1]
        result = [max_right]

        for i in range(len(nums) - 2, -1, -1):
            if nums[i] >= max_right:
                result.append(nums[i])
                max_right = nums[i]

        result.reverse()
        return result
