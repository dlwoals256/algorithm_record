x, y = map(list, input().split())
s, t = "", ""

for e in x:
    if e.isdigit():
        s += e
    else:
        break

for e in y:
    if e.isdigit():
        t += e
    else:
        break

print(int(s) + int(t))