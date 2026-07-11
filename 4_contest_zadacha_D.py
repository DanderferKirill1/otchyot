t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())
    a = input().strip()
    INF = 10**9
    dp = [INF] * (n + 2)
    dp[0] = 0
 
    for i in range(n + 1):
        if dp[i] > k:
            continue
        is_surface = (i == 0) or (i <= n and a[i-1] == 'L')
        if is_surface:
            for d in range(1, m + 1):
                j = i + d
                if j > n + 1:
                    break
                if j == n + 1:
                    dp[j] = min(dp[j], dp[i])
                else:
                    if a[j-1] == 'C':
                        continue
                    dp[j] = min(dp[j], dp[i])
        else:
            j = i + 1
            if j <= n + 1:
                if j == n + 1:
                    dp[j] = min(dp[j], dp[i] + 1)
                else:
                    if a[j-1] == 'C':
                        continue
                    dp[j] = min(dp[j], dp[i] + 1)
 
    print("YES" if dp[n + 1] <= k else "NO")
