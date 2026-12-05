# Nevermind, now THIS is my ugliest submission to AoC.
# I'm sure there's some interesting math on doing this smart.
# Too bad this works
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


with open("input") as f:
    input = f.read().strip()[1:-1:].split("] [")
    #input.append('-')
    print(input)
    mySet = set()
    seedID=0
    total = 0
    farthestHit = 0
    while(True):
        print("Seed " + str(seedID))
        print("Total: " + str(total))
        print("Farthest hit: " + str(farthestHit))
        seedID+=1
        arr_int = rng.integers(low=0, high=len(input), size=10000000)#100000000)
        ans = 0
        for idx, oper in enumerate(arr_int):
            ans = parseOp(ans, input[oper])
            if(ans not in mySet):
                print("New hit!" + str(ans))
                print("len on seed:" + str(idx))
                if(idx > farthestHit):
                    farthestHit = idx
                total+=ans
                mySet.add(ans)

