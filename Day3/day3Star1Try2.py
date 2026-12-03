with open("input") as f:
    input = f.read().strip().splitlines()
    print(input)
    numLines = len(input)
    square = 0
    for rowIdx, row in enumerate(input):
        for colIdx, spot in enumerate(row):
            i=1
            while(((rowIdx+i)<numLines) and ((colIdx+i)<len(row))):
                if(input[rowIdx+i][colIdx+i] == '#' and input[rowIdx+i][colIdx] == '#' and input[rowIdx] [colIdx+i]== '#' and input[rowIdx][colIdx] == '#') :
                    square+=1
                i+=1
    print(square)

        