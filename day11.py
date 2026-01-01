file=open('day11input.txt','r')
lines=file.readlines()
lines=[x.strip().split() for x in lines]
for x in lines:
    x[0]=x[0].strip(':')
a={'out':[]}
for b in lines:
    a[b[0]]=[]
for b in lines:
    for c in b[1:]:
        a[c].append(b[0])
print(a)
skibidi={}
def countways(thingy,number):
    global a
    if (thingy!="you"):
        temp=0
        for i in a[thingy]:
            if (i in skibidi.keys()):
                temp+=skibidi[i]
            else:
                temp+=countways(i,number)
        if (thingy not in skibidi.keys()):
            skibidi[thingy]=temp
        return temp
    else:
        return 1
print(countways("out",0))
skibidi={}
def countways2(thingy,search):
    global a
    if (thingy!=search):
        temp=0
        for i in a[thingy]:
            if (i in skibidi.keys()):
                temp+=skibidi[i]
            else:
                temp+=countways2(i,search)
        if (thingy not in skibidi.keys()):
            skibidi[thingy]=temp
        return temp
    else:
        return 1
m1=countways2("out","fft")
skibidi={}
m2=countways2("fft","dac")
skibidi={}
m3=countways2("dac","svr")
skibidi={}
sum=m1*m2*m3
m1=countways2("out","dac")
skibidi={}
m2=countways2("dac","fft")
skibidi={}
m3=countways2("fft","svr")
skibidi={}
sum+=m1*m2*m3
print(sum)