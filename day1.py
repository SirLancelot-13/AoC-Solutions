import sys
data = [line.strip() for line in sys.stdin.read().strip().splitlines() if line.strip()]
pos = 50
part1 = 0
part2 = 0
for line in data:
    d = int(line[1:])
    if line[0] == 'R':
        first_k = (100 - pos) % 100
        if first_k == 0:
            first_k = 100
        if first_k <= d:
            part2 += 1 + (d - first_k)//100
        pos = (pos + d) % 100
    else:
        first_k = pos % 100
        if first_k == 0:
            first_k = 100
        if first_k <= d:
            part2 += 1 + (d - first_k)//100
        pos = (pos - d) % 100
    if pos == 0:
        part1 += 1
print(part1)
print(part2)