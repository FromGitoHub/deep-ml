import math
def orthogonal_projection(v, L):
    return [  L[i] * sum(v[i]*L[i] for i in range(len(L)))/sum(L[i]**2 for i in range(len(L))) for i in range(len(L))]
   
    pass
