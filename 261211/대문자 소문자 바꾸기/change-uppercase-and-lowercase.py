x = list(input())
s = ""
for e in x:
    if e.islower():
        s += e.upper()
    else:
        s += e.lower()
print(s)