"""
Binary Search
Question 17 — Kth Missing Positive Number
LeetCode #1539 — Easy
This introduces a different binary-search technique: searching based on the number of missing elements.
Problem Description
Given a strictly increasing array of positive integers arr and a positive integer k, return the kth positive integer that is missing from the array.

Example 1
Input:
arr = [2, 3, 4, 7, 11]
k = 5

Expected Output:
9
The missing positive integers are:
1, 5, 6, 8, 9, 10, 12, 13, ...
            ↑
        5th missing
Missing numbers: 1, 5, 6, 8, 9, 10. The fifth missing number is 9.

Example 2
Input:
arr = [1, 2, 3, 4]
k = 2

Expected Output:
6
Missing numbers:
5, 6, 7, 8, ...
   ↑
2nd missing

Example 3
Input:
arr = [4, 7, 9, 10]
k = 3

Expected Output:
3
Missing numbers:
1, 2, 3, 5, 6, 8, ...
      ↑
  3rd missing

Target Complexity
Time: O(log n)
Space: O(1)
"""
arr = [2, 3, 4, 7, 11]
k = 5

l = 0
r = len(arr) - 1
while l <= r:
    m = (l + r) // 2
    miss = arr[m] - (m + 1)
    if miss >= k:
        r = m - 1
    else:
        l = m + 1
print(l + k)