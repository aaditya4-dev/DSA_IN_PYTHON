"""
Problem: Longest Consecutive Sequence

Given an unsorted array of integers nums, return the length of the longest
consecutive elements sequence.

Examples:
    Input: nums = [100, 4, 200, 1, 3, 2]
    Output: 4

    Input: nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    Output: 9
"""


# Brute Force Approach
# class Solution:
#     def longestConsecutive(self, nums: list[int]) -> int:
#         if not nums:
#             return 0
#
#         lookup: dict[int, int] = {num: i for i, num in enumerate(nums)}
#         longest = 0
#
#         for num in nums:
#             x = num
#             count = 1
#             while x + 1 in lookup:
#                 x += 1
#                 count += 1
#             if count > longest:
#                 longest = count
#
#         return longest


# Better Approach
# class Solution:
#     def longestConsecutive(self, nums: list[int]) -> int:
#         if not nums:
#             return 0
#
#         sorted_nums = sorted(nums)
#         longest = 1
#         count = 0
#         last_smaller: int | None = None
#
#         for num in sorted_nums:
#             if last_smaller is not None and num - 1 == last_smaller:
#                 count += 1
#                 last_smaller = num
#             elif num != last_smaller:
#                 count = 1
#                 last_smaller = num
#             if count > longest:
#                 longest = count
#
#         return longest


# Optimal Approach
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        longest = 0

        for x in num_set:
            if x - 1 not in num_set:
                curr = x
                count = 1
                while curr + 1 in num_set:
                    curr += 1
                    count += 1
                if count > longest:
                    longest = count

        return longest
