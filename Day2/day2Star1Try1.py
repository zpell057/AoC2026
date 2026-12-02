with open("input") as f:
    input = f.read().strip()
    #input = "obbvb"
    s = "roygbv"
    i=1
    j=0
    while(j<len(input)):
        print("curr str:")
        print(input[j])
        if(s[i%6] == input[j]):
            j+=1
        i+=1
    print(i-1)
        