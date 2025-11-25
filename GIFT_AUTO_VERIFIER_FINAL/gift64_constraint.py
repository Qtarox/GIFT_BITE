from sage.all import *
from sage.rings.polynomial.pbori import *


def SingleSbox( y3, y2, y1, y0):
    x0 = y0 + y1 + y0*y1 + y2 + y3 + 1
    x1 = y0 + y0*y1 + y2 + y0*y2 + y3
    x2 = y1 + y2 + y0*y3 + y1*y3 + y1*y2*y3
    x3 = y0 + y1*y3 + y0*y2*y3
    return x3, x2, x1, x0


def Sbox( Y ):
    Z = [ R(0) for i in range(4)]
    Z[:4] = SingleSbox(Y[0], Y[1], Y[2], Y[3])
    return Z



if __name__ == '__main__':
    size = 4
    R = declare_ring( [ Block( 'x', size ),'u' ], globals() )
    X = [R(x(i)) for i in range(size)]
    diff_in = [1, 0, 0, 0] # input difference
    diff_out = [1, 0, 1, 1] # output difference
    r = 0 # number of rounds
    print(R, X, diff_in)
    for i in range(size):
        X[i] += diff_in[i] * R(u)
    print("X", X)
    X = Sbox(X)
    print("X", X)
    for i in range(size):
        d = X[i] / R(u) 
        print(f"{d} = {diff_out[i]}")

    
    
