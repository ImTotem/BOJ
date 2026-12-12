import sys
input = lambda: sys.stdin.readline().rstrip()

def main():
    n, m = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(m)]
    
    parent = list(range(n))
    rank = [0] * n
    
    def union(a, b):
        a, b = find(a), find(b)
        if rank[a] < rank[b]: a, b = b, a
        
        parent[b] = a
        rank[a] += rank[a] == rank[b]
    
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        
        return parent[x]
    
    for i, (a, b) in enumerate(edges):
        if find(a) == find(b):
            return i + 1
        union(a, b)

    return 0

if __name__ == '__main__':
	print(main())
