# This is starting to get real embarrassing..
# I would maybe like to try doing it in prolog. We will see.
# 
grid = []
with open("input") as f:
    for line in f:
        grid.append(list(line.strip()))


lenX = len(grid[0])
lenY = len(grid)

def blockedUp(x,y):
    if(y<=0):
        return(True)
    charUp = grid[y-1][x]
    if(charUp == 'L' or charUp == 'J' or charUp == '-' or charUp == '#'):
        return(True)
    return(False)

def blockedDown(x,y):
    if(y>=(lenY-1)):
        return(True)
    charDown = grid[y+1][x]
    if(charDown == '#' or charDown == '-' or charDown == '7' or charDown == 'F'):
        return(True)
    return(False)

def blockedLeft(x,y):
    if(x<=0):
        return(True)
    charLeft = grid[y][x-1]
    if(charLeft == '#' or charLeft == '|' or charLeft == 'J' or charLeft == '7'):
        return(True)
    return(False)

def blockedRight(x,y):
    if(x>=(lenX-1)):
        return(True)
    charRight = grid[y][x+1]
    if(charRight == '#' or charRight == '|' or charRight == 'F' or charRight == 'L'):
        return(True)
    return(False)

def whatGoesThere(x,y):

    if(blockedUp(x,y) and blockedDown(x,y)):
        return('-')
    if(blockedRight(x,y) and blockedLeft(x,y)):
        return('|')
    if(blockedDown(x,y) and blockedRight(x,y)):
        return('J')
    if(blockedDown(x,y) and blockedLeft(x,y)):
        return('L')
    if(blockedUp(x,y) and blockedRight(x,y)):
        return('7')
    if(blockedUp(x,y) and blockedLeft(x,y)):
        return('F')
    if((x>=1) and (x<lenX-1)): # -
        charLeft = grid[y][x-1]
        charRight = grid[y][x+1]
        if((charLeft in "LF-") and (charRight in "J7-")):
            return('-')
    if((y>=1) and (y<lenY-1)): # |
        charUp = grid[y-1][x]
        charDown = grid[y+1][x]
        if((charUp in "7F|") and (charDown in "LJ|")):
            return('|')
    if((x>=1) and (y>=1)): # J
        charUp = grid[y-1][x]
        charLeft = grid[y][x-1]
        if((charUp in "7F|") and (charLeft in "LF-")):
            return('J')

    if((y>=1) and (x<lenX-1)): # L
        charUp = grid[y-1][x]
        charRight = grid[y][x+1]
        if((charUp in "7F|") and (charRight in "J7-")):
            return('L')

    if((x>=1) and (y<lenY-1)): # 7
        charLeft = grid[y][x-1]
        charDown = grid[y+1][x]
        if((charDown in "LJ|") and (charLeft in "LF-")):
            return('7')


    if((x<lenX-1) and (y<lenY-1)): # F
        charRight = grid[y][x+1]
        charDown = grid[y+1][x]
        if((charDown in "LJ|") and (charRight in "J7-")):
            return('F')
    return('.')
changes = -1

while(changes !=0):
    changes = 0
    for i in range(lenX):
        for j in range(lenY):
            if(grid[j][i] == '.'):
                newChar = whatGoesThere(i,j)
                grid[j][i] = newChar
                if(newChar != '.'):
                    changes+=1


points = 0
answ = ""


for y, line in enumerate(grid):
    
    for x, char in enumerate(line):
        answ+=char
        base = 0
        if(char == '|'):
            base = 2
        if(char == '-'):
            base = 3
        if(char == 'F'):
            base = 5
        if(char == '7'):
            base = 7
        if(char == 'L'):
            base = 11
        if(char == 'J'):
            base = 13   
        points+=(base*(1+y+1000*x))                                                                       
    answ+='\n'

print(answ)
print(points)