"""
Binary Search
Question 16 — Magnetic Force Between Two Balls
LeetCode #1552 — Medium ⭐ Binary Search on Answer
Problem Description
You are given positions of baskets:
position = [1, 2, 3, 4, 7]
m = 3
You need to place m balls into these baskets.
The magnetic force between two balls is the absolute difference between their positions.
Return the largest possible minimum magnetic force between any two balls.

Example 1
position = [1, 2, 3, 4, 7]
m = 3

Expected Output:
3
One optimal placement is:
Ball 1 → position 1
Ball 2 → position 4
Ball 3 → position 7
Distances:
4 - 1 = 3
7 - 4 = 3
minimum distance = 3
Could we make the minimum distance 4?
Start at 1
next ball needs position >= 5
→ choose 7
next ball needs position >= 11
→ impossible
So 4 doesn't work, while 3 does.
Therefore:
answer = 3
Example 2
position = [5, 4, 3, 2, 1, 1000000000]
m = 2

Expected Output:
999999999
Place the balls at:
1 and 1000000000

Target Complexity
Time:  O(n log n + n log(max(position) - min(position)))
Space: depends on sorting
"""

position = [5, 4, 3, 2, 1, 1000000000]
m = 2

position.sort()
l = 1
r = position[-1] - position[0]
res = 0
while l <= r:
    d = (l + r) // 2
    last = position[0]
    count = 1
    for i in range(1, len(position)):
        if position[i] - last >= d:
            last = position[i]
            count += 1
        else:
            continue
    if count >= m:
        res = d
        l = d + 1
    else:
        r = d - 1
print(res)


