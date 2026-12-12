import sys
input = sys.stdin.readline

from math import inf

n = int(input())

dp = [inf] * (n + 10)
dp[0] = 0
for i in 1, 2, 5, 7: dp[i] = 1

for i in range(3, n + 1):
    for j in 1, 2, 5, 7:
        dp[i] = min(dp[i], dp[i - j] + 1)

print(dp[n])
