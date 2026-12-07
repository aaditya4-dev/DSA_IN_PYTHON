"""
Problem: Largest Element in an Array

Given an array of integers nums, return the value of the largest element in it.

Examples:
    Input: nums = [2, 5, 1, 3, 0]
    Output: 5

    Input: nums = [8, 10, 5, 7, 9]
    Output: 10
"""


# Optimal Approach
class Solution:
    def largestElement(self, nums: list[int]) -> int:
        largest = nums[0]
        for num in nums:
            if num > largest:
                largest = num
        return largest
