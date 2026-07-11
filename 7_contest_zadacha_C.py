t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    l, r = 0, n - 1
    ans = 0
    left_damage = 0
    right_damage = 0
    turn = 0
 
    while l <= r and k > 0:
        if l == r:
            if k >= a[l] - left_damage - right_damage:
                ans += 1
            break
 
        L = a[l] - left_damage
        R = a[r] - right_damage
 
        if turn == 0:
            if k >= 2 * L - 1 and R > L - 1:
                k -= 2 * L - 1
                ans += 1
                l += 1
                right_damage += L - 1
                left_damage = 0
                turn = 1
            elif R <= L - 1 and k >= 2 * R:
                k -= 2 * R
                ans += 1
                r -= 1
                left_damage += R
                right_damage = 0
                turn = 0
            else:
                left_hits = (k + 1) // 2
                right_hits = k // 2
                left_damage += left_hits
                right_damage += right_hits
                if right_damage >= a[r]:
                    ans += 1
                    r -= 1
                    right_damage = 0
                k = 0
        else:
            if k >= 2 * R - 1 and L > R - 1:
                k -= 2 * R - 1
                ans += 1
                r -= 1
                left_damage += R - 1
                right_damage = 0
                turn = 0
            elif L <= R - 1 and k >= 2 * L:
                k -= 2 * L
                ans += 1
                l += 1
                right_damage += L
                left_damage = 0
                turn = 1
            else:
                right_hits = (k + 1) // 2
                left_hits = k // 2
                right_damage += right_hits
                left_damage += left_hits
                if left_damage >= a[l]:
                    ans += 1
                    l += 1
                    left_damage = 0
                k = 0
 
    print(ans)
