import sys
input = lambda: sys.stdin.readline().rstrip()

def main():
    n, m, r = map(int, input().split())
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    
    for i in range(n + 1): graph[i].sort()

    i = 1
    ans = [0] * n
    stack = [r]
    while stack:
        u = stack.pop()
        if ans[u - 1]: continue
        
        ans[u - 1] = i
        i += 1

        for v in graph[u]:
            if ans[v - 1]: continue
            stack.append(v)

    return '\n'.join(map(str, ans))

if __name__ == '__main__':
    print(main())