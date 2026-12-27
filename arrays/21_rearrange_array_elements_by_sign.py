"""
Problem: Rearrange Array Elements by Sign

You are given a 0-indexed integer array nums of even length consisting of an
equal number of positive and negative integers.

Rearrange the elements of nums such that:
- Every consecutive pair of integers has opposite signs.
- For all integers with the same sign, their relative order is preserved.
- The rearranged array begins with a positive integer.

Return the modified array.

Examples:
    Input: nums = [3, 1, -2, -5, 2, -4]
    Output: [3, -2, 1, -5, 2, -4]

    Input: nums = [-1, 1]
    Output: [1, -1]
"""


# Brute Force Approach
# class Solution:
#     def rearrangeArray(self, nums: list[int]) -> list[int]:
#         pos: list[int] = []
#         neg: list[int] = []
#
#         for num in nums:
#             if num > 0:
#                 pos.append(num)
#             else:
#                 neg.append(num)
#
#         result = [0] * len(nums)
#         for i in range(len(nums) // 2):
#             result[2 * i] = pos[i]
#             result[2 * i + 1] = neg[i]
#
#         return result


# Optimal Approach
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        result = [0] * len(nums)
        pos = 0
        neg = 1

        for num in nums:
            if num > 0:
                result[pos] = num
                pos += 2
            else:
                result[neg] = num
                neg += 2

        return result
