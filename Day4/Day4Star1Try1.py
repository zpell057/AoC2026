# Each year I tell myself "meumeumeu I always got stuck on stupid stuff last year, but I am a better programmer now so it will be better" and each year I AM WRONG
# My mistakes:
# Keeping the same wildcard replacements between tries. This works for example 1 but not 2
# Keeping my logic for both so each try made no sense (forgot to comment one of the lines). 
with open("input") as f:
    totalInstr = 0
    for line in f:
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

        #print(len(instr))
        totalInstr+=len(instr)
    print("totalInstr: ")
    print(totalInstr)