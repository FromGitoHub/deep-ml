import math
def wrongness(forecast, actual):
    variance = 0
    for i in range(0,len(forecast)):
        variance += (forecast[i] - actual[i])**2
    return math.sqrt(variance/len(forecast))
    pass
