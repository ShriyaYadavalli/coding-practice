"""
Problem: Reverse String
LeetCode: #344
Difficulty: Easy
Pattern: Two Pointers

Problem Description:
Write a function that reverses an array of characters in place.
You must modify the original array without creating another array.

Example 1:
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

Example 2:
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]

Time Complexity: O(n)
Space Complexity: O(1)
"""


class Solution:
    def reverseString(self, s: list[str]) -> None:
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]

            left += 1
            right -= 1
