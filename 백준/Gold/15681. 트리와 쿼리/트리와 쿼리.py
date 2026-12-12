import sys
input = lambda: sys.stdin.readline().rstrip()

n, r, q = map(int, input().split())
graph = [[] for _ in range(n + 1)]

for _ in range(n - 1):
    u, v =  map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

qs = [int(input()) for _ in range(q)]

visited = [0] * (n + 1)
stack = [(r, 0, 0)]

while stack:
    u, p, s = stack.pop()

    if s: visited[p] += visited[u]; continue
    
    visited[u] = 1
    stack.append((u, p, 1))

    for v in graph[u]:
        if v == p: continue
        stack.append((v, u, 0))

for i in qs:
    print(visited[i])
