t = int(input())
for _ in range(t):
  n,m = map(int, input().split())
  b = [int(num) for num in input().split()]
  cnt = [0]*m
  pref = [0]*m
  a=[0]*n
  ans = 1
  for i in range(1,n+1):
    cnt[b[i-1]]+=1
  for j in range(1,m):
    pref[j]= pref[j-1]+cnt[j-1]
 
  for k in range(n):
    flag = False
    if b[k] == 0:
      a[k] = 1
      continue
    elif k>0 and b[k-1]<b[k]:
      flag = True
    elif k<(n-1) and b[k+1]<b[k]:
      flag = True
    if not flag:
      ans = 0
      print(0)
      break
 
    hight = pref[b[k]]
    low = 1
 
    if k>0 and b[k-1]<b[k]-1:
      low = pref[b[k]-1]+1
    if k<(n-1) and b[k+1]<b[k]-1:
      low = pref[b[k]-1]+1
    a[k] = hight - low +1
  if ans!=0:    
    for c in a:
      ans = (ans*c)%676767677
    print(ans)
