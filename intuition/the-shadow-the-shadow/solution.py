import math
def shadow(arrow, direction):
    if (direction[1] != 0):
        direction[1] = direction[1]/abs(direction[1])
    if (direction[0] != 0):
        direction[0] = direction[0]/abs(direction[0])
    return  (arrow[1]*direction[1] + arrow[0]*direction[0])/math.sqrt(direction[0]**2 + direction[1]**2)