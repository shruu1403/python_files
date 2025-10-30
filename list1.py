list=[1,0,3,4,5]
sum=0
for i in list :
    sum=sum+i
n=len(list)
print(n*(n+1)//2 - sum)