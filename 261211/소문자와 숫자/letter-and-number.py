x = list(input())
s = ""
for e in x:
    if e.isalpha() or e.isdigit():
        s += e
print(s.lower())