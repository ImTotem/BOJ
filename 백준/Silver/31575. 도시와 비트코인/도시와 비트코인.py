import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())
city = [list(map(int, input().split())) for _ in range(m)]

dp = [[0] * (n + 1) for _ in range(m + 1)]
dp[m][0] = 1

for y in range(m):
    for x in range(n):
        if city[y][x] == 0: continue
        dp[y][x] = dp[y - 1][x] or dp[y][x - 1]

print(('No', 'Yes')[dp[m - 1][n - 1]])
