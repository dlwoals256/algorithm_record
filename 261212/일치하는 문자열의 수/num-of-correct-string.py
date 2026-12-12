n, s = input().split()
n = int(n)
cnt = 0

for _ in range(n):
    if input() == s:
        cnt += 1

print(cnt)