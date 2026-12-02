with open("input") as f:
    input = f.read().strip()
    print(len(input))
    # Frequencies collected using notepad++ lol
    input =  "r" * 238 + "v" * 210 + "b" * 131  + "g" * 0 + "y" * 106 + "o" * 288 
    print(input)
    s = "roygbv"
    i=1
    j=0
    while(j<len(input)):
        #print("curr str:")
        #print(input[j])
        if(s[i%6] == input[j]):
            j+=1
        i+=1
    print(i-1)


# Took me a longlong time to realise that starting on r is +6 and not +0.
