"""
Problem: Longest Subarray with Sum K

Given an array of integers nums and an integer k, return the length of the
longest subarray whose elements sum to k. If no such subarray exists, return 0.

Examples:
    Input: nums = [10, 5, 2, 7, 1, 9], k = 15
    Output: 4

    Input: nums = [-1, 1, 1], k = 1
    Output: 3
"""


# Sliding Window Approach (Non-Negative Integers)
# class Solution:
#     def longestSubarray(self, nums: list[int], k: int) -> int:
#         left = 0
#         curr_sum = 0
#         max_len = 0
#
#         for right, num in enumerate(nums):
#             curr_sum += num
#             while left <= right and curr_sum > k:
#                 curr_sum -= nums[left]
#                 left += 1
#             if curr_sum == k:
#                 max_len = max(max_len, right - left + 1)
#
#         return max_len


# Optimal Approach
class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        prefix_sum_index: dict[int, int] = {}
        curr_sum = 0
        max_len = 0

        for i, num in enumerate(nums):
            curr_sum += num
            if curr_sum == k:
                max_len = i + 1
            if curr_sum - k in prefix_sum_index:
                max_len = max(max_len, i - prefix_sum_index[curr_sum - k])
            if curr_sum not in prefix_sum_index:
                prefix_sum_index[curr_sum] = i

        return max_len
