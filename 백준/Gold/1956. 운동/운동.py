import sys
input = lambda: sys.stdin.readline().rstrip()

from math import inf

v, e = map(int, input().split())
dist = [[inf] * (v + 1) for _ in range(v + 1)]

for _ in range(e):
    a, b, c = map(int, input().split())
    dist[a][b] = c

for k in range(1, v + 1):
    for i in range(1, v + 1):
        for j in range(1, v + 1):
            if dist[i][j] <= dist[i][k] + dist[k][j]: continue
            dist[i][j] = dist[i][k] + dist[k][j]

ans = min(dist[i][i] for i in range(1, v + 1))
print((-1, ans)[ans != inf])
