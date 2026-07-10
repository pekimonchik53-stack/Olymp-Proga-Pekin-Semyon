MOD = 10 ** 9 + 7
n, k = map(int, input().split())
dp = [0] * (n + 1)
pref = [0] * (n + 1)
dp[0] = 1
pref[0] = 1
for i in range(1, n + 1):
    left = i - k - 1
    if left >= 0:
        dp[i] = (pref[i - 1] - pref[left]) % MOD
    else:
        dp[i] = pref[i - 1] % MOD
    pref[i] = (pref[i - 1] + dp[i]) % MOD
print(dp[n] % MOD)