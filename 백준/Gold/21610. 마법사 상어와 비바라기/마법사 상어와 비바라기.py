import sys

input = sys.stdin.readline

D = [1, 0, -1, 0, 1, -1, -1, 1, 1, -1]
DD = [1, 5, 2, 6, 3, 7, 0, 4]

n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
cmds = [tuple(map(int, input().split())) for _ in range(m)]

clouds = [(n - 1, 0), (n - 1, 1), (n - 2, 0), (n - 2, 1)]

for d, s in cmds:
    idx = DD[d - 1]
    moved = []
    visited = [[0] * n for _ in range(n)]

    for x, y in clouds:
        nx, ny = (x + D[idx] * s) % n, (y + D[idx + 1] * s) % n
        a[nx][ny] += 1
        visited[nx][ny] = 1
        moved.append((nx, ny))

    for x, y in moved:
        cnt = 0
        for i in range(4, 8):
            nx, ny = x + D[i], y + D[i + 1]
            if not (0 <= nx < n and 0 <= ny < n and a[nx][ny] > 0): continue
            cnt += 1
        a[x][y] += cnt

    clouds = []
    for x in range(n):
        for y in range(n):
            if not (visited[x][y] == 0 and a[x][y] >= 2): continue
            a[x][y] -= 2
            clouds.append((x, y))

print(sum(map(sum, a)))
