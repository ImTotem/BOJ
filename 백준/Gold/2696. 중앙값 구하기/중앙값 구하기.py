import sys
from math import ceil
from bisect import insort

input = lambda: sys.stdin.readline().rstrip()

def main():
  m = int(input())
  a = sum([list(map(int, input().split())) for _ in range(ceil(m / 10))], [])

  sort = []
  ans = []

  for i in range(m):
    insort(sort, a[i])
    if i % 2: continue
    ans.append(sort[i // 2])

  return f'{len(ans)}\n' + '\n'.join(' '.join(map(str, ans[i : i + 10])) for i in range(0, len(ans), 10))

if __name__ == '__main__':
  for _ in range(int(input())):
    print(main())
