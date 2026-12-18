import math
def best_slope(xs, ys):
    espx = sum(xs[i] for i in range(len(xs)))/len(xs)
    espy = sum(xs[i] for i in range(len(xs)))/len(ys)
    cov = sum(ys[i] *xs[i] for i in range(len(ys)))
    varx = sum(xs[i] **2 for i in range(len(xs)))
    return cov/varx