s = list(input())
x = 0
for e in s:
    if e.isdigit():
        x += int(e)
print(x)