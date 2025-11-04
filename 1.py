n = input("nhap chuoi:")
print(len(n))
for i in n:
    print(f"'{i}': {n.count(i)}")