"""
Problem: Longest Substring Without Repeating Characters
LeetCode: #3
Difficulty: Medium
Pattern: Sliding Window / Hashing

Description:
Given a string s, find the length of the longest
substring without repeating characters.

Example 1:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with a length of 3.

Example 2:
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with a length of 1.

Example 3:
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with a length of 3.

Time Complexity: O(?)
Space Complexity: O(?)
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}
        left = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]

            if char in char_index and char_index[char] >= left:
                left = char_index[char] + 1

            char_index[char] = right

            max_length = max(max_length, right - left + 1)

        return max_length
