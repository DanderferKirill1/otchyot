t = int(input())
 
for _ in range(t):
    n, m = map(int, input().split())
    c = []
    for i in range(n):
        row = list(map(int, input().split()))
        c.append([0] + row)
 
    dp = [[-10**9] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0
 
    for i in range(1, n + 1):
        for s in range(m + 1):
            for invest in range(s + 1):
                if dp[i-1][s - invest] >= 0:
                    val = dp[i-1][s - invest] + c[i-1][invest]
                    if val > dp[i][s]:
                        dp[i][s] = val
 
    print(dp[n][m])
