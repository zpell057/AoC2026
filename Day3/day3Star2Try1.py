# The bruteforce solution was easier to find than I expected. Same alg but rotating the square along its borders
with open("input") as f:
    input = f.read().strip().splitlines()
    print(input)
    numLines = len(input)
    square = 0
    for rowIdx, row in enumerate(input):
        for colIdx, spot in enumerate(row):
            i=1
            while(((rowIdx+i)<numLines) and ((colIdx+i)<len(row))):
                for j in range(i):
                    if(input[rowIdx+i][colIdx+i-j] == '#' and input[rowIdx+i-j][colIdx] == '#' and input[rowIdx+j] [colIdx+i]== '#' and input[rowIdx][colIdx+j] == '#') :
                        square+=1
                i+=1
    print(square)

        