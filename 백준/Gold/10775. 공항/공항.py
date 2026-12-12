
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
    g = int(input())
    p = int(input())
    gs = list(int(input()) for _ in range(p))

    parent = list(range(g + 1))
    
    ans = 0
    for x in gs:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        
        if x == 0: return ans
        parent[x] = x - 1
        ans += 1

    return ans


if __name__ == "__main__":
    print(main())
