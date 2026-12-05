# My ugliest submission to date. SO glad it worked first try bcz I did not want to work in this
# We'll see how star 2 punishes me for that...
def A(orig, arg,arg3):
    if(orig == 0):
        return int(arg)
    return(int(str(orig)+str(arg)))

def AStar(orig, arg,arg3):
    return(orig*arg)

def ADiv(orig, arg,arg3):
    return(orig//arg)

def Areplace(orig,toRep,arg):
    return(int(str(orig).replace(str(toRep),str(arg))))

def AOctal(orig,arg,arg3):
    return(int(str(oct(orig))[2::]))

def Backspace(orig,arg,arg3):
    return(orig//10)

def parseOp(orig,op):
    if("*" in op):
        return(AStar(orig,int(op[1::]),0))
    if("/" in op):
        return(ADiv(orig, int(op[1::]),0))
    if("->" in op):
        return(Areplace(orig,int(op[:op.find("->"):]),int(op[op.find("->")+2])))
    if("oct" in op):
        return(AOctal(orig,0,0))
    if("bksp" in op):
        return(Backspace(int(orig),0,0))
    if("-" in op):
        return(orig)
    else:
        return(A(orig, op, 0))


with open("input") as f:
    input = f.read().strip()[1:-1:].split("] [")
    input.append('-')
    print(input)
    mySet = set()
    ans = 0
    for alpha, x in enumerate(input):
        for beta, y in enumerate(input):
            for gamma, z in enumerate(input):
                print(x+" "+y+" "+z)
                rep = parseOp(parseOp(parseOp(0,x),y),z)
                print(rep)
                mySet.add(int(rep))

    total = 0
    for elem in mySet:
        total+=elem
    print(total)