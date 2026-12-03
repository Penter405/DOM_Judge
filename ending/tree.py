"""
input a integer k represent nodes amount, and  node name will be 0 to (n-1)
in the next k-1 row
you  will see two integer splited by whitespace
represent edge
and do this below
for node in range(k)
    now=0
    dfs(node)#add now to sum of each node's distance to root
    print(now)
    
"""
MOD = 10**9 + 7

dp = [0] * 100
dp[0] = 1

for k in range(1, 100):

    for s in range(99, k - 1, -1):
        dp[s] = (dp[s] + dp[s-k]) % MOD

    total = k * (k + 1) // 2

    if total % 2 == 0:
        target = total // 2
        print(k, dp[target] * pow(2, MOD - 2, MOD) % MOD)
    else:
        print(k, 0)