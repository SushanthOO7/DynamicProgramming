"""
Binary Search
Question 13 — Find K Closest Elements
LeetCode #658 — Medium
Problem Description
Given a sorted integer array arr, two integers k and x, return the k elements closest to x.
The returned elements should be in ascending order.
An integer a is considered closer to x than b if:
|a - x| < |b - x|
or, when the distances are equal:
a < b
Example 1
arr = [1, 2, 3, 4, 5]
k = 4
x = 3

Expected Output:
[1, 2, 3, 4]

Example 2
arr = [1, 2, 3, 4, 5]
k = 4
x = -1

Expected Output:
[1, 2, 3, 4]

Example 3
arr = [1, 1, 2, 3, 4, 5]
k = 4
x = 3

Expected Output:
[1, 2, 3, 4]

Target Complexity
Time: O(log(n-k) + k)
Space: O(k) for the returned result
"""

arr = [1, 1, 2, 3, 4, 5]
k = 4
x = 3

l = 0
r = len(arr) - k
while l < r:
    m = (l + r) // 2
    if x - arr[m] > arr[m + k] - x:
        l = m + 1
    else:
        r = m
print(arr[l:l + k])