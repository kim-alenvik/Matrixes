import matplotlib.pyplot as plt
from matrix import *
import sys
def main():
    data = loadtxt(file)
    X =[]
    Y =[]

    for i in range(len(data)):
        X.append(data[i][0])
        Y.append(data[i][1])

    Xp = powers(X,0,1)
    Yp = powers(Y,1,1)
    Xpt = transpose(Xp)
    [[b],[m]] = matmul(invert(matmul(Xpt,Xp)),matmul(Xpt,Yp))
    
    Y2 = []
    for i in range(len(X)):
        Y2.append(m*X[i] + b)

    plt.plot(X,Y,'ro')
    plt.plot(X,Y2)
    plt.show()

if __name__ == "__main__":
    file = sys.argv[1]
    main()