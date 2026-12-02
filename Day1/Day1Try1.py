with open("input") as f:
    arr = [0]*1000
    for line in f:
        print(line, end="")
        arr[int(line)]+=1


        
    top1 = arr.index(max(arr))
    arr[top1] = 0
    top2 = arr.index(max(arr))
    arr[top2] = 0
    top3 = arr.index(max(arr))
    arr[top3] = 0
    print("Mult: ")
    print(top1*top2*top3)