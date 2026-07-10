t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    max_product = 0
    for i in range(6):
        for j in range(6 - i):
            k = 5 - i - j
            product = (a + i) * (b + j) * (c + k)
            if product > max_product:
                max_product = product
    print(max_product)