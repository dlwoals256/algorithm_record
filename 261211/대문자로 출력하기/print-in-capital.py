x = list(input())
s = ""
for e in x:
    if e.isalpha():
        s += e
print(s.upper())