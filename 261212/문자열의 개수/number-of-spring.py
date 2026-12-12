cnt = 0
i = 1
out = []
while True:
    x = input()
    if x == "0":
        print(cnt)
        for e in out:
            print(e)
        break
    if i % 2 != 0:
        out.append(x)
    cnt += 1
    i += 1
    