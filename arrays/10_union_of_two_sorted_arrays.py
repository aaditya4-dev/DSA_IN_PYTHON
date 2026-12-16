"""
Problem: Union of Two Sorted Arrays

Given two sorted arrays nums1 and nums2, return an array that contains the
union of these two arrays in sorted order. The union should contain only
distinct elements present in either nums1 or nums2.

Examples:
    Input: nums1 = [1, 2, 3, 4, 5], nums2 = [1, 2, 7]
    Output: [1, 2, 3, 4, 5, 7]

    Input: nums1 = [3, 4, 6, 7, 9, 9], nums2 = [1, 5, 7, 8, 8]
    Output: [1, 3, 4, 5, 6, 7, 8, 9]
"""


# Brute Force Approach
# class Solution:
#     def unionArray(self, nums1: list[int], nums2: list[int]) -> list[int]:
#         seen: set[int] = set()
#         for num in nums1:
#             seen.add(num)
#         for num in nums2:
#             seen.add(num)
#         return sorted(seen)


# Optimal Approach
class Solution:
    def unionArray(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n, m = len(nums1), len(nums2)
        i = j = 0
        result: list[int] = []

        while i < n and j < m:
            if nums1[i] <= nums2[j]:
                if not result or result[-1] != nums1[i]:
                    result.append(nums1[i])
                i += 1
            else:
                if not result or result[-1] != nums2[j]:
                    result.append(nums2[j])
                j += 1

        while i < n:
            if not result or result[-1] != nums1[i]:
                result.append(nums1[i])
            i += 1

        while j < m:
            if not result or result[-1] != nums2[j]:
                result.append(nums2[j])
            j += 1

        return result
