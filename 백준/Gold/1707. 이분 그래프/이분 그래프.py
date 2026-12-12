import sys
input = lambda: sys.stdin.readline().rstrip()
from collections import deque

def main():
    n, e = map(int, input().split())
    graph = [[] for _ in range(n + 1)]
    for _ in range(e):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)

    visited = [0] * (n + 1)

    for i in range(1, n + 1):
        if visited[i]: continue

        q = deque([i])
        visited[i] = 1

        while q:
            u = q.popleft()

            for v in graph[u]:
                if visited[v] and visited[v] == visited[u]:
                    return 'NO'
                    
                if visited[v]: continue
                
                visited[v] = -visited[u]
                q.append(v)

    return 'YES'

if __name__ == '__main__':
    for _ in range(int(input())):
        print(main())
