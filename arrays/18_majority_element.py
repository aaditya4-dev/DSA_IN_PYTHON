"""
Problem: Majority Element

Given an array nums of size n, return the majority element.

The majority element is the element that appears more than floor(n / 2) times.
If no majority element exists, return -1.

Examples:
    Input: nums = [3, 2, 3]
    Output: 3

    Input: nums = [2, 2, 1, 1, 1, 2, 2]
    Output: 2
"""


# Brute Force Approach
# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         n = len(nums)
#         checked: set[int] = set()
#
#         for num in nums:
#             if num not in checked:
#                 count = 0
#                 for candidate in nums:
#                     if candidate == num:
#                         count += 1
#                 if count > n // 2:
#                     return num
#                 checked.add(num)
#
#         return -1


# Better Approach
# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         n = len(nums)
#         counts: dict[int, int] = {}
#
#         for num in nums:
#             counts[num] = counts.get(num, 0) + 1
#
#         for key, count in counts.items():
#             if count > n // 2:
#                 return key
#
#         return -1


# Optimal Approach
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        candidate = 0

        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1

        verify_count = 0
        for num in nums:
            if num == candidate:
                verify_count += 1

        return candidate if verify_count > n // 2 else -1
