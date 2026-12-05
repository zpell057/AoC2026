# I guess that part 2 was just mean towards MEGA-BRUTEFORCERS (I would have left my computer running overnight, idk)
with open("input") as f:
    line = f.read().replace('\n','').strip()

    instr = []
    line = line.strip()
    solved = False
    while(len(instr)<len(line) and solved == False):
        instr = list(line[:len(instr)+1:])
        
        # check:
        solved = True
        for idx in range(len(line)):

            # a '?' in the line is not the same as a color. More permissive.
            if(line[idx] == '?'):
                continue
            
            # Wildcard 
            if(instr[idx%len(instr)] == '?'):
                instr[idx%len(instr)] = line[idx]

            if(instr[idx%len(instr)] != line[idx]):
                solved = False
                break

    print(len(instr))
