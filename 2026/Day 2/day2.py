with open("input.txt", "r") as file:
    program = file.readline().strip()

instructions = {x[1]: x[0] for x in enumerate("roygbv")}

def execute(prog):
    total = 0

    currentChar = "r"

    for char in prog:
        diff = instructions[char] - instructions[currentChar]
    
        if diff < 0:
            diff += 6
        if diff == 0:
            diff = 6
    
        total += diff
    
        currentChar = char

    return total

newProg = ""
for char in "rvbgyo":
    newProg += char*program.count(char)

print(execute(program))
print(execute(newProg))
