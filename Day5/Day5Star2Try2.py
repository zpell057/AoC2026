# Smarter version of latest thing.
# Iteratively apply all operations on elements in the set (init = {'0'}). 
# Put those answers in a new set. Merge the new set with original set. 
# If the set does not grow, we are only hitting starting conditions 
# that have been tested before.
# 
# No chance I would've figured this out at midnight.

import numpy as np

rng = np.random.default_rng()


def A(orig, arg,arg3):
    if(orig == 0):
        return int(arg)
    rep = int(str(orig)+str(arg))
    if(rep > 9999):
        rep = orig
    return(rep)

def AStar(orig, arg,arg3):
    if(orig*arg > 9999):
        return(orig)
    return(orig*arg)

def ADiv(orig, arg,arg3):
    return(orig//arg)

def Areplace(orig,toRep,arg):
    return(int(str(orig).replace(str(toRep),str(arg))))

def AOctal(orig,arg,arg3):
    octo = int(str(oct(orig))[2::])
    if(octo > 9999):
        return(orig)
    return(octo)

def Backspace(orig,arg,arg3):
    return(orig//10)

def parseOp(orig,op):
    
    if("*" in op):
        rep = AStar(orig,int(op[1::]),0)
    elif("/" in op):
        rep = ADiv(orig, int(op[1::]),0)
    elif("->" in op):
        rep = Areplace(orig,int(op[:op.find("->"):]),int(op[op.find("->")+2]))
    elif("oct" in op):
        rep = AOctal(orig,0,0)
    elif("bksp" in op):
        rep = Backspace(int(orig),0,0)
    elif("-" in op):
        rep  = orig
    else:
        rep = A(orig, op, 0)


    if(rep > 9999):
        print(op)
        raise ValueError("Age cannot be >9999")
    
    return(rep)


with open("ex") as f:
    input = f.read().strip()[1:-1:].split("] [")
    #input.append('-')
    print(input)
    mySet = set()
    mySet.add(0)
    while(True):
        newSet = set()
        for idx1, elem in enumerate(mySet):
            for idx2, oper in enumerate(input):
                newSet.add(parseOp(elem,oper))


        preMergeSize = len(mySet)
        mySet = mySet | newSet
        if(len(mySet)==preMergeSize): # Did not grow, only hitting known starting points
            break
    total = 0
    for elem in mySet:
        total+=elem
    print(total)

