"""
Problem: Permutation in String
LeetCode: #567
Difficulty: Medium
Pattern: Sliding Window / Hashing

Problem Description:
Given two strings, s1 and s2, return True if s2 contains
a substring that is a permutation of s1.
Otherwise, return False.

A permutation contains the exact same characters and
character frequencies, but they can appear in a different order.

Example 1:
Input: s1 = "ab", s2 = "eidbaooo"
Output: True
Explanation: "ba" is a permutation of "ab".

Example 2:
Input: s1 = "ab", s2 = "eidboaoo"
Output: False
Explanation: No substring of s2 is a permutation of s1.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = {}
        window_count = {}

        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        window_size = len(s1)

        for i in range(window_size):
            char = s2[i]
            window_count[char] = window_count.get(char, 0) + 1

        if s1_count == window_count:
            return True

        for right in range(window_size, len(s2)):
            new_char = s2[right]
            window_count[new_char] = window_count.get(new_char, 0) + 1
            left_char = s2[right - window_size]
            window_count[left_char] -= 1
            if window_count[left_char] == 0:
                del window_count[left_char]
            if s1_count == window_count:
                return True

        return False
