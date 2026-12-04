
"""
Problem: Find the Index of the First Occurrence in a String
LeetCode: #28
Difficulty: Easy
Pattern: String Matching

Description:
Given two strings needle and haystack, return the index
of the first occurrence of needle in haystack.
Return -1 if needle is not part of haystack.

Example 1:
Input: haystack = "sadbutsad", needle = "sad"
Output: 0

Example 2:
Input: haystack = "leetcode", needle = "leeto"
Output: -1

Time Complexity: O(n × m)
Space Complexity: O(1) 
"""

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)

        for i in range(n - m + 1):
            if haystack.startswith(needle, i):
                return i

        return -1