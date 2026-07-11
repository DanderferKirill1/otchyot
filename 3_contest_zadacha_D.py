import sys
 
data = sys.stdin.read().strip().split()
if not data:
    sys.exit()
 
it = iter(data)
n = int(next(it))
m = int(next(it))
 
gold = []
for _ in range(n):
    row = []
    for _ in range(m):
        row.append(int(next(it)))
    gold.append(row)
 
dp = [[0] * m for _ in range(n)]
 
for i in range(n):
    for j in range(m):
        best = 0
        if i > 0:
            best = max(best, dp[i-1][j])
        if j > 0:
            best = max(best, dp[i][j-1])
        if i > 0 and j > 0:
            best = max(best, dp[i-1][j-1])
        dp[i][j] = gold[i][j] + best
 
print(dp[n-1][m-1])
