"""
Problem: Intersection of Two Sorted Arrays

Given two sorted integer arrays nums1 and nums2, return an array representing
their intersection in sorted order.

Examples:
    Input: nums1 = [1, 2, 2, 3, 3, 4, 5, 6], nums2 = [2, 3, 3, 5, 6, 6, 7]
    Output: [2, 3, 3, 5, 6]

    Input: nums1 = [1, 2, 3], nums2 = [4, 5, 6]
    Output: []
"""


# Brute Force Approach
# class Solution:
#     def intersectionArray(self, nums1: list[int], nums2: list[int]) -> list[int]:
#         seen: set[int] = set()
#         for num1 in nums1:
#             for num2 in nums2:
#                 if num1 == num2:
#                     seen.add(num2)
#         return sorted(seen)


# Optimal Approach
class Solution:
    def intersectionArray(self, nums1: list[int], nums2: list[int]) -> list[int]:
        i = j = 0
        result: list[int] = []

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                i += 1
            elif nums2[j] < nums1[i]:
                j += 1
            else:
                result.append(nums1[i])
                i += 1
                j += 1

        return result
