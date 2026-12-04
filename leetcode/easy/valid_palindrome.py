
"""
Problem: Valid Palindrome
LeetCode: #125
Difficulty: Easy
Pattern: Two Pointers / Strings

Description:
Given a string s, determine if it is a palindrome,
considering only alphanumeric characters and ignoring
cases.

Example 1:
Input: s = "A man, a plan, a canal: Panama"
Output: True

Example 2:
Input: s = "race a car"
Output: False

Example 3:
Input: s = " "
Output: True

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        cleaned = ""
        for char in s:
            if char.isalnum():
                cleaned += char

        return cleaned == cleaned[::-1]
