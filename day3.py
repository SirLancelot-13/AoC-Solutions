def findMax(x):
    y=str(x)
    a=""
    b=0
    for i in range(-11,0,1):
        a+=max(y[b:i])
        b=y.index(a[-1],b)+1
    a+=max(y[b:])
    return int(a)
sum=0
i=-67
while (i!=67):
    i=int(input())
    if i==67:
        print("Goodbye!")
        break
    else:
        num=int(i)
        print(num)
        sum=sum+findMax(num)
print("The sum is:", sum)