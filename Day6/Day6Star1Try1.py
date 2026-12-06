# Spent a lot of time figuring out how I mixed my variables and types
# This problem was fun though
# Strategy: Delete edges of the square (lights with 3 or 2 wires) until we only have the middle point
with open("input") as f:
    nodes = set()
    edges = ""
    for line in f:
        line = line.strip()
        origin, _ , rest = line.partition("-")
        rest = rest.split(",")
        for idx, elem in enumerate(rest):
            nodes.add(origin)
            nodes.add(elem)
            edge = "&"+str(origin) + "* - &" + str(elem)+"*"
            edges+=(edge+'\n')
    while(len(nodes)>1):
        nodesToDelete = set()
        for node in nodes:
            nodeStr = "&"+str(node)+"*"
            nodeFreq = edges.count(nodeStr)
            if(nodeFreq<4):
                nodesToDelete.add(node)
        newEdges = ""
        for line in edges.splitlines():
            line = line.strip()
            splitLine = line.split("* - &")
            firstNum = splitLine[0][1::]
            secondNum = splitLine[1][:-1:]
            if((firstNum not in nodesToDelete) and (secondNum not in nodesToDelete)):
                newEdges += (line+'\n')
        nodes = nodes.difference(nodesToDelete)
        edges = newEdges

    print(nodes)