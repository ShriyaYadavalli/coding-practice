"""
Problem: Valid Anagram
LeetCode: #242
Difficulty: Easy
Pattern: Hashing / Frequency Counting

Description:
Given two strings s and t, return True if t is an
anagram of s, and False otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: True

Example 2:
Input: s = "rat", t = "car"
Output: False

Time Complexity: O(n)
Space Complexity: O(k)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        t_count = {}

        for char in s:
            s_count[char] = s_count.get(char, 0) + 1

        for char in t:
            t_count[char] = t_count.get(char, 0) + 1

        return s_count == t_count
