import sys
input = lambda: sys.stdin.readline().rstrip()
# sys.setrecursionlimit(10**8)

from math import gcd, lcm, inf, ceil, perm, comb
from collections import Counter, deque, defaultdict
from heapq import heapify, heappop, heappush
from bisect import bisect_left, bisect_right
from functools import cmp_to_key, cache
from itertools import accumulate as iacc, combinations as icomb, permutations as iperm
from string import ascii_lowercase, ascii_uppercase

MOD = 100_000_007
D = [-1, 0, 1, 0, -1, -1, 1, 1, -1]

def main():
    n, m = map(int, input().split())
    w = m + 2
    graph = [[1] * w] + [[1, *map(int, input()), 1] for _ in range(n)] + [[1] * w]
    parent = list(range((n + 2) * w))
    size = [1 - v for row in graph for v in row]

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        a, b = find(a), find(b)
        if a == b: return
        if size[a] < size[b]: a, b = b, a
        parent[b] = a
        size[a] += size[b]

    for y in range(1, n + 1):
        for x in range(1, m + 1):
            if graph[y][x]: continue
            cur = y * w + x
            if not graph[y][x + 1]: union(cur, cur + 1)
            if not graph[y + 1][x]: union(cur, cur + w)

    for y in range(1, n + 1):
        for x in range(1, m + 1):
            if not graph[y][x]: continue
            cur = y * w + x
            adj = {find(cur - 1), find(cur + 1), find(cur - w), find(cur + w)}
            graph[y][x] = (1 + sum(size[r] for r in adj)) % 10

    return '\n'.join(''.join(map(str, row[1:-1])) for row in graph[1:-1])


if __name__ == "__main__":
    print(main())
