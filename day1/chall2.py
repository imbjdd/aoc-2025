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
            if start >= 100:
                k+=start//100
        elif first_char == "L":
            if start == 0:
                k-=1
                # to avoid the case where start = 0 and L = x
            start -= int(rest)
            if start <= 0:
                k+=(abs(start)//100+1)
        start = (start + 100**10) % 100
        print("line:", line)
        print("start:", start)
        print("k:", k)
    print(k)