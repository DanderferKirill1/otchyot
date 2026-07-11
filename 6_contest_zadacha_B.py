n = int(input())
c = [list(map(int, input().split())) for _ in range(n)]
 
INF = 10**18
dp = [[INF] * n for _ in range(1 << n)]
dp[1][0] = 0
 
for mask in range(1 << n):
    for v in range(n):
        if not (mask & (1 << v)):
            continue
        cur = dp[mask][v]
        if cur == INF:
            continue
        for u in range(n):
            if mask & (1 << u):
                continue
            nmask = mask | (1 << u)
            val = cur + c[v][u]
            if val < dp[nmask][u]:
                dp[nmask][u] = val
 
full = (1 << n) - 1
ans = INF
for v in range(1, n):
    if dp[full][v] + c[v][0] < ans:
        ans = dp[full][v] + c[v][0]
 
if n == 1:
    ans = 0
 
print(ans)
