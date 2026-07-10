n, k = map(int, input().split())
a = list(map(int, input().split()))
max_xor = 0
def go(start, depth, current_xor):
    global max_xor
    if depth == k:
        max_xor = max(max_xor, current_xor)
        return
    for i in range(start, n):
        go(i + 1, depth + 1, current_xor ^ a[i])
go(0, 0, 0)
print(max_xor)