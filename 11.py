n = list(map(int,input().split()))
a=0
for i in n:
    if i%2==0:
        a=a+i
print(a)