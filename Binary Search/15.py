"""
Binary Search
Question 15 — Smallest Divisor Given a Threshold
LeetCode #1283 — Medium
Problem Description
You are given an integer array nums and an integer threshold.
Choose a positive integer divisor.
Divide every number in nums by the divisor and round each result up to the nearest integer.
Add all those results together.
Return the smallest divisor such that the total is less than or equal to threshold.

Example 1
nums = [1, 2, 5, 9]
threshold = 6

Expected Output:
5
For divisor 5:
ceil(1 / 5) = 1
ceil(2 / 5) = 1
ceil(5 / 5) = 1
ceil(9 / 5) = 2
total = 1 + 1 + 1 + 2 = 5
5 <= threshold 6 ✅

But divisor 4:
ceil(1 / 4) = 1
ceil(2 / 4) = 1
ceil(5 / 4) = 2
ceil(9 / 4) = 3
total = 7
7 > 6 ❌
Therefore:
answer = 5

Example 2
nums = [44, 22, 33, 11, 1]
threshold = 5

Expected Output:
44

Target Complexity
Time:  O(n log(max(nums)))
Space: O(1)
"""
from math import ceil

nums = [1, 2, 5, 9]
threshold = 6

l = 1
r = max(nums)
res = -1
while l <= r:
    t = (l + r) // 2
    s = 0
    for i in nums:
        value = ceil(i / t)
        s += value
    if s <= threshold:
        res = t
        r = t - 1
    else:
        l = t + 1
print(res)