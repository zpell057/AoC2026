# Turns out I do sort of remember how to do recursive funcs
def parseCoords(coords):
    x = int(coords[:coords.find(","):])
    y = int(coords[coords.find(",")+1::])
    return(x,y)
instr = ""
with open("input") as f:

    
    def lineOfLetter(letter):
        f.seek(0)
        for line in f:
            beforeIs = line[:line.find("is")-1:]
            if(beforeIs == letter):
                return(line.strip())
        raise ValueError("Letter not found!")
        

    def findLet(letter):
        line = lineOfLetter(letter)
        if("at" in line):
            coords = line[line.find("at")+3::]
            x,y = parseCoords(coords)
            return(x,y)

        if("from" in line):
            otherLetter = line[line.find("from")+5::]
            x,y = findLet(otherLetter)
            delta = line[line.find("is")+3 : line.find("from")-1:]
            dx,dy = parseCoords(delta)
            return(x+dx,y+dy)
        if("between" in line):
            letter1 = line[line.find("between")+8:line.find("and")-1:]
            letter2 = line[line.find("and")+4::]
            x1,y1 = findLet(letter1)
            x2,y2 = findLet(letter2)
            return((x1+x2)/2,(y1+y2)/2)
        raise ValueError("Recursion not recursing?")

    print(findLet("SHOVEL"))
