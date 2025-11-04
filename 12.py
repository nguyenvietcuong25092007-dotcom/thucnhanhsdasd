n = list(map(int,input().split()))

a = 0
b = None

for i in n:
    z=n.count(i)
    if z>a :
        a = z
        b=i

print(a)
print(b)

