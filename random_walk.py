import math
import numpy as np
import matplotlib.pyplot as plt

def genWalk(n, d):
    randArray = np.random.rand(d, n)
    for dim in randArray:
        for i in range(n):
            dim[i] = 1 if dim[i] >= 0.5 else -1
    return randArray

def sumWalk(ar, step):
    res = []
    for dim in ar:
        res.append(step * np.sum(dim))
    return res

def cumSumWalk(ar, step):
    pass

    
def plot2dwalks(num):
    n = [10, 1000, 100000]
    for am in n:
        x, y = [], []
        for i in range(num):
            xi, yi = sumWalk(genWalk(am, 2), 0.5)
            x.append(xi)
            y.append(yi)
        plt.figure()
        plt.title(f"{num} random walks of distance {am}")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.scatter(x, y)
        limf = int(math.sqrt(am) * 2)
        plt.xlim([-limf, limf])
        plt.ylim([-limf, limf])
        plt.grid(True)
        plt.show()

plot2dwalks(1000)
# indeed, the distance * ~sqrt(n) when increasing the n