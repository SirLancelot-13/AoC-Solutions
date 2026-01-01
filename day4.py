import numpy as np
def dividelist(string,number):
    list=[]
    for i in range(number-1,len(string),number):
        list.append(string[i-number+1:i+1])
    return list
first_row=input()
l=len(first_row)
grid=input()
grid=dividelist(grid,l)
for i in range(len(grid)):
    grid[i]=list(grid[i])
for i in range(len(grid)):
    for j in range(l):
        if (grid[i][j]=='@'):
            grid[i][j]=1
        else:
            grid[i][j]=0
def count(grid,l):
    matrix=np.array([[0,]*(l+2)]*(l+2))
    matrix[1:l+1,1:l+1]=np.array(grid)
    count=0
    for i in range(1,l+1):
        for j in range(1,l+1):
            if ((np.sum(np.matmul(matrix[i-1:i+2,j-1:j+2],np.array([[1],[1],[1]])))<5)and(matrix[i][j]==1)):
                count+=1
    return count
def removethings(grid,l):
    matrix=np.array([[0,]*(l+2)]*(l+2))
    matrix[1:l+1,1:l+1]=np.array(grid)
    listofremovals=[]
    for i in range(1,l+1):
        for j in range(1,l+1):
            if ((np.sum(np.matmul(matrix[i-1:i+2,j-1:j+2],np.array([[1],[1],[1]])))<5)and(matrix[i][j]==1)):
                listofremovals.append([i-1,j-1])
    for x in listofremovals:
        grid[x[0]][x[1]]=0
    return grid
sum=0
while (count(grid,l)>0):
    sum+=count(grid,l)
    grid=removethings(grid,l)
print(sum)
