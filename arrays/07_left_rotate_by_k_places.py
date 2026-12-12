"""
Problem: Left Rotate the Array by K Places

Given an integer array nums and a non-negative integer k, rotate the array
to the left by k steps in-place.

Examples:
    Input: nums = [1, 2, 3, 4, 5, 6, 7], k = 3
    Output: [4, 5, 6, 7, 1, 2, 3]

    Input: nums = [3, 4, 1, 5, 3, -5], k = 8
    Output: [1, 5, 3, -5, 3, 4]
"""


# Brute Force Approach
# class Solution:
#     def rotateArray(self, nums: list[int], k: int) -> list[int]:
#         n = len(nums)
#         if n <= 1:
#             return nums
#
#         k %= n
#         if k == 0:
#             return nums
#
#         temp = nums[:k]
#         for i in range(k, n):
#             nums[i - k] = nums[i]
#         for i in range(n - k, n):
#             nums[i] = temp[i - (n - k)]
#
#         return nums


# Optimal Approach
class Solution:
    def rotateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        if n <= 1:
            return nums

        k %= n
        if k == 0:
            return nums

        def reverse(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, k - 1)
        reverse(k, n - 1)
        reverse(0, n - 1)

        return nums
