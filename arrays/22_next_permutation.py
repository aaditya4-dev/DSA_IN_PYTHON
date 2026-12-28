"""
Problem: Next Permutation

A permutation of an array of integers is an arrangement of its members into a
sequence or linear order.

Given an array of integers nums, find the next lexicographically greater
permutation of nums in-place. If such arrangement is not possible, rearrange
it as the lowest possible order (i.e., sorted in ascending order).

Examples:
    Input: nums = [1, 2, 3]
    Output: [1, 3, 2]

    Input: nums = [3, 2, 1]
    Output: [1, 2, 3]

    Input: nums = [1, 1, 5]
    Output: [1, 5, 1]
"""


# Optimal Approach
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        ind = -1

        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                ind = i
                break

        if ind == -1:
            nums.reverse()
            return

        for i in range(n - 1, ind, -1):
            if nums[i] > nums[ind]:
                nums[i], nums[ind] = nums[ind], nums[i]
                break

        left = ind + 1
        right = n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
