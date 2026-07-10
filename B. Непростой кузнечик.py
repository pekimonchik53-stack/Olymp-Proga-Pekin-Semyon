MOD = 10**9 + 7
l, r = map(int, input().split())
dp = [0] * (r + 1)
dp[1] = 1
for i in range(1, r + 1):
    if dp[i]:
        for j in range(i * 2, r + 1, i):
            dp[j] += dp[i]
            if dp[j] >= MOD:
                dp[j] -= MOD
print(sum(dp[l:r + 1]) % MOD)