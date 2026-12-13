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
    n = int(input())
    hos = [sorted(map(int, input().split())) for _ in range(n)]
    d = int(input())

    segs = [[r - d, l] for l, r in hos if r - l <= d]
    coords = sorted(set(sum(segs, [])))
    idx = {v: i for i, v in enumerate(coords)}
    diff = [0] * (len(coords) + 1)

    for a, b in segs:
        diff[idx[a]] += 1
        diff[idx[b] + 1] -= 1

    return max(iacc(diff))

if __name__ == "__main__":
    print(main())
