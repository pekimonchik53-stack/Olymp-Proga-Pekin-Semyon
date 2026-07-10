sps = []
t = int(input())
for i in range(t):
    summa = 0
    n, a, b = list(map(int, input().split()))
    if n % 2 == 0:
        if a > b / 2:
            summa += b * n / 2
        else:
            summa += a * n
    else:
        if a > b / 2:
            summa += b * (n - 1) / 2 + a
        else:
            summa += a * n
    sps.append(summa)
for z in sps:
    print(int(z))