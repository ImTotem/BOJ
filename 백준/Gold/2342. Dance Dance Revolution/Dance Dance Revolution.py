import sys
input = lambda: sys.stdin.readline().rstrip()

from math import inf

a = list(map(int, input().split()))
n = len(a) - 1

def f(u, v):
    if u == 0: return 2
    if u == v: return 1
    if abs(u - v) == 2: return 4
    return 3

dp = [[[inf] * 5 for _ in range(5)] for _ in range(n + 1)]
dp[0][0][0] = 0

for i in range(n):
    for l in range(5):
        for r in range(5):
            dp[i + 1][a[i]][r] = min(dp[i + 1][a[i]][r], dp[i][l][r] + f(l, a[i]))
            dp[i + 1][l][a[i]] = min(dp[i + 1][l][a[i]], dp[i][l][r] + f(r, a[i]))

print(min(map(min, dp[n])))
