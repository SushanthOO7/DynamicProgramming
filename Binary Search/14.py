"""
Binary Search
Question 14 — Minimum Number of Days to Make m Bouquets
LeetCode #1482 — Medium
This is another Binary Search on Answer problem, similar to Koko and Ship Packages.
Problem Description
You are given:
bloomDay = [1, 10, 3, 10, 2]
m = 3
k = 1
- bloomDay[i] = the day the ith flower blooms.
- You need to make exactly m bouquets.
- Each bouquet requires k adjacent flowers.
Return the minimum number of days you must wait until you can make m bouquets.
If it's impossible, return -1.

Example 1
bloomDay = [1, 10, 3, 10, 2]
m = 3
k = 1

Expected Output:
3
On day 3, these flowers have bloomed:
bloomDay: [1, 10, 3, 10, 2]
             X      X
status:    [✓, X, ✓, X, ✓]
Since k = 1, each bloomed flower can make one bouquet.
So we can make 3 bouquets.

Example 2
bloomDay = [1, 10, 3, 10, 2]
m = 3
k = 2

Expected Output:
-1
We need:
m × k
= 3 × 2
= 6 flowers
but there are only 5 flowers.

Example 3
bloomDay = [7, 7, 7, 7, 12, 7, 7]
m = 2
k = 3

Expected Output:
12
Remember that the k flowers for each bouquet must be adjacent.

Target Complexity
Time:  O(n log(max(bloomDay)))
Space: O(1)
"""

bloomDay = [7, 7, 7, 7, 12, 7, 7]
m = 2
k = 3
if m * k > len(bloomDay):
    print(-1)
else:
    l = min(bloomDay)
    r = max(bloomDay)
    res = -1
    while l <= r:
        day = (l + r) // 2
        flowers = 0
        bouquets = 0
        for i in bloomDay:
            if i <= day:
                flowers += 1
            else:
                flowers = 0
            if flowers == k:
                bouquets += 1
                flowers = 0
        if bouquets >= m:
            res = day
            r = day - 1
        else:
            l = day + 1
    print(res)