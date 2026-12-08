"""
Problem: Second Largest Element in an Array

Given an array of integers nums, return the second-largest distinct element
in the array without sorting. If the second-largest element does not exist,
return -1.

Examples:
    Input: nums = [1, 2, 4, 7, 7, 5]
    Output: 5

    Input: nums = [10, 10, 10]
    Output: -1
"""


# Brute Force Approach
# class Solution:
#     def _largest(self, nums: list[int]) -> int:
#         largest = nums[0]
#         for num in nums:
#             if num > largest:
#                 largest = num
#         return largest
#
#     def secondLargestElement(self, nums: list[int]) -> int:
#         if len(nums) < 2:
#             return -1
#         largest = self._largest(nums)
#         smaller: set[int] = {num for num in nums if num < largest}
#         if not smaller:
#             return -1
#         second_largest = next(iter(smaller))
#         for num in smaller:
#             if num > second_largest:
#                 second_largest = num
#         return second_largest


# Optimal Approach
class Solution:
    def secondLargestElement(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return -1

        largest = nums[0]
        second_largest: int | None = None

        for num in nums:
            if num > largest:
                second_largest = largest
                largest = num
            elif num < largest and (second_largest is None or num > second_largest):
                second_largest = num

        return -1 if second_largest is None else second_largest
