file=open('day5input.txt','r')
lines=file.readlines()
b=[]
for i in range(len(lines)):
    lines[i]=lines[i].strip()
    if (lines[i]==""):
        break
    a=lines[i].index("-")
    b.append([int(lines[i][0:a]),int(lines[i][a+1:])])
print(b)
count=0
for j in range(i+1,len(lines)):
    lines[j]=lines[j].strip()
    if (lines[j]==""):
        continue
    for x in b:
        if int(lines[j]) in range(x[0],x[1]+1):
            count+=1
            break
print(count)

#part-2
b.sort()
merged=[]
x1=b[0]
for x2 in b[1:]:
    if x2[0] <= x1[1] + 1:
        x1=[x1[0], max(x1[1], x2[1])]
    else:
        merged.append(x1)
        x1=x2
merged.append(x1)

fresh=0
for x3 in merged:
    fresh += (x3[1] - x3[0] + 1)
print(fresh)
