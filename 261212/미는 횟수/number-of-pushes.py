a = input()
b = input()

n = 1

for i in range(len(a)):
    a = a[-1] + a[:-1]
    if a == b:
        print(n)
        break
    elif i == len(a)-1:
        print(-1)
    n += 1