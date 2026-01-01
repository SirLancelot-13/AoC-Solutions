file=open('day9input.txt','r')
lines=file.readlines()
a=[]
for i in lines:
    if lines.index(i)!=(len(lines)-1):
        a.append(i[:-1].split(','))
    else:
        a.append(i.split(','))
print(a)
maximum=0
for j in a:
    for k in a:
        if (j!=k):
            if (abs((int(j[0])-int(k[0]))*(int(j[1])-int(k[1])))>maximum):
                maximum=abs((int(j[0])-int(k[0])+1)*(int(j[1])-int(k[1])+1))
print(maximum)
file.close()
f=open("day9p2.txt","w")
x=max(b[0] for b in a)
y=max(b[1] for b in a)
grid=['.'*(int(y)+2),]*(int(x)+2)
for m in a:
    grid[int(m[0])]=grid[int(m[0])][:int(m[1])]+"X"+grid[int(m[0])][int(m[1])+1:]
for m in a:
    for n in a:
        if (m!=n):
            if (m[0]==n[0]):
                for o in range(min(int(m[1]),int(n[1]))+1,max(int(m[1]),int(n[1]))):
                    grid[int(m[0])]=grid[int(m[0])][:o]+"O"+grid[int(m[0])][o+1:]
            if (m[1]==n[1]):
                for o in range(min(int(m[0]),int(n[0]))+1,max(int(m[0]),int(n[0]))):
                    grid[o][:int(m[0])]+"O"+grid[o][int(m[0])+1:]
for skibidi in grid:
    skibidi=skibidi+'\n'
f.writelines(grid)
f.close()