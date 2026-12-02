with open("input") as f:
    arr = [0]*1000
    for line in f:
        print(line, end="")
        arr[int(line)]+=1

    for i, entry in enumerate(arr):
        if(entry == 0):
            arr[i] = 1000
        
    bot1 = arr.index(min(arr))
    arr[bot1] = 1000
    bot2 = arr.index(min(arr))
    arr[bot2] = 1000
    bot3 = arr.index(min(arr))
    arr[bot3] = 1000
    print("Mult: ")
    print(bot1*bot2*bot3)