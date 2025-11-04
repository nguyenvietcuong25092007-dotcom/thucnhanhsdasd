list1 = list(map(int,input().split()))
list2 = list(map(int,input().split()))
list = [*list1,*list2]
list.sort()
print(list)