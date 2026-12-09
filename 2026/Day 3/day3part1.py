with open("input.txt", "r") as file:
    lines = [line.strip() for line in file]

total = 0

for r in range(len(lines)):
    for c in range(len(lines[r])):
        if lines[r][c] == ".": continue

        for ch in range(len(lines[r][c:])):
            if lines[r][c+ch] == "." or r+ch > len(lines)-1 or ch == 0:
                continue
            
            if lines[r+ch][c] == "#" and lines[r+ch][c+ch] == "#":
                total += 1

print(total)
