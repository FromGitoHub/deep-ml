import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]):
    ba = [[0 for i in range(len(X))] for i in range(len(X[0]))]
    for i in range(len(X[0])):
        for j in range(len(X)):
            ba[i][j] = X[j][i]
    prod1 = [[0 for i in range(len(ba))] for i in range(len(X[0]))]
    for i in range(len(X[0])):
        for j in range(len(ba)):
            for k in range(len(X)):
                prod1[i][j] += ba[i][k]*X[k][j]
    
    inv = np.linalg.inv(prod1)
    yprime = [0 for i in range(len(ba))]
    for i in range(len(y)):
        for j in range(len(ba)):
            yprime[j] += ba[j][i]*y[i]
    theta = [0 for i in range(len(inv))]
    for i in range(len(theta)):
        for j in range(len(yprime)):
            theta[i] += inv[i][j]*yprime[j]
    return theta


