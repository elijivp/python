
import os
import math

def is_prime(a):
    return all(a % i for i in xrange(2, a))

smpl = []
for i in range(2, 30):
    prt = map(lambda s: s if i % s == 0 else None, smpl)
    prt = filter(None, prt)
    # print "i = ", i, "; Smls: ", smpl, "Prt : ", prt
    print("{}: {}".format(i, prt))

    if len(prt) == 0:
        smpl.append(i)
