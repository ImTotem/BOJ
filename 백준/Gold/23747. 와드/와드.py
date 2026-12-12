import sys
input = lambda: sys.stdin.readline().rstrip()

r, c = map(int, input().split())
world = [list(input()) for _ in range(r)]
hr, hc = map(int, input().split())
hr -= 1; hc -= 1

ans = [['#'] * c for _ in range(r)]

D = [0, 1, 0, -1, 0]

DD = dict(zip('DRUL', range(4)))

def ward():
    stack = [(hr, hc)]
    
    while stack:
        y, x = stack.pop()
        if world[y][x] != world[hr][hc]: continue
        if ans[y][x] == '.': continue
            
        ans[y][x] = '.'

        for i in range(4):
            nx, ny = x + D[i], y + D[i + 1]

            if not (0 <= nx < c and 0 <= ny < r): continue
            stack.append((ny, nx))
    
for cmd in input():
    if cmd == 'W': ward(); continue

    i = DD[cmd]
    hc, hr = hc + D[i], hr + D[i + 1]

for i in range(4):
    nx, ny = hc + D[i], hr + D[i + 1]
    if not (0 <= nx < c and 0 <= ny < r): continue
    ans[ny][nx] = '.'
ans[hr][hc] = '.'

print(*map(lambda x:''.join(x), ans), sep='\n')
