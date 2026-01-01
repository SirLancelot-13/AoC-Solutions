file=open('day7input.txt','r')
lines=file.readlines()
lines=[line.strip() for line in lines]
result=0
l=len(lines[0])
vis=[[0]*l for skibidi in range(len(lines))]
def thingy(lines,i,j):
    global result
    if (i<len(lines[0]) and (j<len(lines)) and (i>=0) and (j>=0)):
        if (lines[j][i]=="^" and vis[j][i]==0):
            result+=1
            vis[j][i]=1
            thingy(lines,i-1,j)
            thingy(lines,i+1,j)
            return
        elif (lines[j][i]=="." or lines[j][i]=="S") and vis[j][i]==0:
            thingy(lines,i,j+1)
            return
        else:
            return
thingy(lines,lines[0].index('S'),0)
print(result)
#part 2
result2=1
visited=[[0]*l for skibidi in range(len(lines))]
