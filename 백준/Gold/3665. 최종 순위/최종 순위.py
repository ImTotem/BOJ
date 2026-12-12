import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

def main():
    n = int(input())
    t = list(map(int, input().split()))

    graph = [[0] * (n + 1) for _ in range(n + 1)]
    indegree = [0] * (n + 1)

    for i in range(n):
        for j in range(i + 1, n):
            a, b = t[i], t[j]
            graph[a][b] = 1
            indegree[b] += 1
    
    m = int(input())
    for _ in range(m):
        a, b = map(int, input().split())
        
        if graph[a][b]:
            graph[a][b] = 0
            graph[b][a] = 1
            indegree[a] += 1
            indegree[b] -= 1
        else:
            graph[b][a] = 0
            graph[a][b] = 1
            indegree[b] += 1
            indegree[a] -= 1

    q = deque(i for i in range(1, n + 1) if indegree[i] == 0)
    ans = []

    for _ in range(n):
        if not q: return 'IMPOSSIBLE'

        u = q.popleft()
        ans.append(u)

        for v in range(1, n + 1):
            if not graph[u][v]: continue
            indegree[v] -= 1
            
            if indegree[v] != 0: continue
            q.append(v)

    return ' '.join(map(str, ans))

for _ in range(int(input())):
    print(main())
