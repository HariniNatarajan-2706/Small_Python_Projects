a=input("Enter sentence:")
b=a.split(" ")
lists=[]
count=[]
final=[]
for i in b:
    if i not in lists:
        a=b.count(i)
        #print(a)
        lists.append(i)
        count.append(a)
#print(lists)
#print(count)
d=len(lists)
for i in range(0,d):
    final.append([lists[i],count[i]])
print(*final)