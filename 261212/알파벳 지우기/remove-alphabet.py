x = input()
y = input()
s, t = "", ""

for e in x:
    if e.isdigit():
        s += e

for e in y:
    if e.isdigit():
        t += e

print(int(s) + int(t))