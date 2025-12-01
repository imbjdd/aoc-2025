from os import path

with open(path.join(path.dirname(__file__), "input.txt")) as f:
    start = 50 
    k=0

    for line in f:
        line = line.strip()
        print(line)
        first_char = line[0]
        rest = line[1:]
        if first_char == "R":
            start += int(rest)
        elif first_char == "L":
            start -= int(rest)
        start = (start + 100**10) % 100
        if start == 0:
            k+=1
    print(k)