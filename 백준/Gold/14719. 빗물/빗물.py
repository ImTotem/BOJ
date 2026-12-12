import sys
input = lambda: sys.stdin.readline().rstrip()

h, w = map(int, input().split())
a = list(map(int, input().split()))

l, r = 0, w - 1
lm, rm, ans = 0, 0, 0

while l <= r:
    if a[l] <= a[r]:
        lm = max(lm, a[l])
        ans += lm - a[l]
        l += 1
    else:
        rm = max(rm, a[r])
        ans += rm - a[r]
        r -= 1

print(ans)
