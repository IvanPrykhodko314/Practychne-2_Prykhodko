def quadratic(inputlist):
    quadraticList = []
    
    for i in inputlist:
        quadraticList.append(i**2)
    
    print(quadraticList)
    return quadraticList
    
newlist = [1, 2, 3, 4]

quadratic(newlist)        