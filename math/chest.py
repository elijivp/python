
import os
import math
import numpy as np


MONEY = 19000
#MONEY = None
CHESTS = 6

nat = np.arange(1, 20)
cost = 700 * nat
print cost

if MONEY is not None:
    count = 0
    for x in cost:
        if MONEY < x:
            break
        count += 1
        MONEY -= x
        print MONEY
    print 'Can buy', count, ' chests'
elif CHESTS is not None:
    money = 0
    for x in xrange(0, CHESTS):
        money += cost[x]

    print 'For ', CHESTS, ' chests need ', money, 'money'
