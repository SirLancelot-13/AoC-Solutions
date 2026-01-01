file=open('day6input.txt','r')
lines=file.readlines()
c=[]
for line in range(4):
    c.append((lines[line].strip().split()))
b=[]
for line in range(len(lines[-1])):
    if (lines[-1][line]!=" " and lines[-1][line]!="\n"):
        b.append(lines[-1][line])
print(c)
result=0
for i in range(len(c[0])):
    if (b[i]=="+"):
        result+=int(c[0][i])+int(c[1][i])+int(c[2][i])+int(c[3][i])
    else:
        result=result+int(c[0][i])*int(c[1][i])*int(c[2][i])*int(c[3][i])
print(result)
#part 2
result2=0