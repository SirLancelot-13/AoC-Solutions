a=input()
b=a.split(",")
sum1=0
for i in b:
    for j in range(int(i.split("-")[0]),int(i.split("-")[1])+1):
        if (str(j)[:len(str(j))//2]==str(j)[len(str(j))//2:]):
            if len(str(j))%2==0:
                sum1+=j
print(sum1)
#part 2
def checkInvalid(x):
    s=str(x)
    for i in range(2,len(s)+1):
        if (len(s)%i==0):
            if s[:len(s)//i]*i==s:
                return True
    return False
sum2=0
for i in b:
    for j in range(int(i.split("-")[0]),int(i.split("-")[1])+1):
        if (checkInvalid(j)):
            sum2+=j
print(sum2)