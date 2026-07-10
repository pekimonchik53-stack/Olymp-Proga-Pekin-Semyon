s = input().strip()
t = input().strip()
n = len(s)
if s == t:
    print(0)
else:
    doubled = s + s
    pos = doubled.find(t)
    if pos == -1 or pos >= n:
        print(-1)
    else:
        k = (n - pos) % n
        if s[-k:] + s[:-k] == t:
            print(k)
        else:
            print(-1)