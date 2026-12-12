import sys
input = lambda: sys.stdin.readline().rstrip()

d = {k:0 for k in 'SBLP'}

n = int(input())

for _ in range(n):
    a, b = input().split()
    d[a[0]] += int(b)

print(('NO', 'YES')[any(d[i] == 5 for i in d)])