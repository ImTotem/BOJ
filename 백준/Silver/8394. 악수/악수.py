import sys
input = sys.stdin.readline

n = int(input())

cycle = "112358314594370774156178538190998752796516730336954932572910"
print(cycle[n % 60])
