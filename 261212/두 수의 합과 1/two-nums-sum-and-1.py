x, y = map(int, input().split())
t = list(str(x + y))
cnt = 0

for e in t:
    if e == "1":
        cnt += 1

print(cnt)