n = int(input())
x = [int(input()) for _ in range(n)]
x = str(sum(x))

print(x[1:] + x[0])