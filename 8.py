m = list(map(int,input().split()))
n = 0
for i in m:
    n=n+i
tb = n//len(m)

max_m = max(m)

print(n)
print(tb)
print(max_m)