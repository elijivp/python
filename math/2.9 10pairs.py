
import os
import math, random
import itertools

def haspair(num):
    rslt = []
    while True:
        ndigit = num % 10
        if ndigit in rslt:
            return True
        rslt.append(ndigit)
        num /= 10
        if num == 0:
            break

    return False

total = 0
for i in xrange(1000000000, 10000000000):
    if haspair(i):
        total += 1

print total
