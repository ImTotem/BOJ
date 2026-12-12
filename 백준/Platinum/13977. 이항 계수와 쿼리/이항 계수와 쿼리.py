MOD = 10**9 + 7
MAX = 4_000_000

fact = [1] * (MAX + 1)
for i in range(1, MAX + 1):
    fact[i] = fact[i-1] * i % MOD

for _ in range(int(input())):
    n, k = map(int, input().split())
    print(fact[n] * pow(fact[k] * fact[n - k] % MOD, -1, MOD) % MOD)