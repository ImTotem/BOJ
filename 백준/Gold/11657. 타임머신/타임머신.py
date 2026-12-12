import sys
input = lambda: sys.stdin.readline().rstrip()

from math import inf

def main():
    n, m = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(m)]

    dist = [inf] * (n + 1)
    dist[1] = 0
    for i in range(n):
        for a, b, c, in edges:
            if not (dist[a] != inf and dist[b] > dist[a] + c): continue
            dist[b] = dist[a] + c
            
            if i != n - 1: continue
            return -1

    return '\n'.join(('-1', str(dist[i]))[dist[i] != inf] for i in range(2, n + 1))

if __name__ == '__main__':
	print(main())
