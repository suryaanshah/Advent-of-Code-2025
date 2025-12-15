start = 50

zerocount = 0
direction = {'L':-1, 'R':1}

with open('realinput.txt', 'r') as file:

    for line in file:
        start += direction[line[0]]*int(line[1:])
        start %= 100
        if start == 0:
            zerocount+=1
    print(zerocount)
        

    