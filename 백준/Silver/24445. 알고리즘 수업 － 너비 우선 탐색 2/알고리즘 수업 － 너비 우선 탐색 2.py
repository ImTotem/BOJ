import sys
input = lambda: sys.stdin.readline().rstrip()
from collections import deque

n, m, r = map(int, input().split())
graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in range(n + 1): graph[i].sort(reverse=True)

q = deque([r])
visited = [0] * n
visited[r - 1] = 1
i = 2
while q:
    for v in graph[q.popleft()]:
        if visited[v - 1]: continue
        q.append(v)
        visited[v - 1] = i
        i += 1

print(*visited, sep='\n')
