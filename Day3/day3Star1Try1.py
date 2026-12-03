# Was looking for rectangles instead of suquares. Woops.
with open("ex1") as f:
    input = f.read().strip().splitlines()
    print(input)
    #input = "obbvb"
    numLines = len(input)
    print(numLines)
    square = 0
    for rowIdx, row in enumerate(input):
        print("len"+ str(len(row)))
        for colIdx, spot in enumerate(row):
            i=0
            j=0
            print("type:" + str(type(colIdx)) + str(type(rowIdx)))
            while(((rowIdx+j)<numLines) and ((colIdx+i)<len(row))):
                if(input[rowIdx+j][colIdx+i] == '#' and input[rowIdx+j][colIdx] == '#' and input[rowIdx] [colIdx+i]== '#' and input[rowIdx][colIdx] == '#') :
                    square+=1
                    print("square+1 at:")
                    print(rowIdx)
                    print(colIdx)
                i+=1
                j+=1
    print(square)

        