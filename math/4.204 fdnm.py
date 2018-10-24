import numpy as np


test = lambda x: (x+1)%3 == 0 and (x+2)%5 == 0 and (x+3)%7 == 0 and (x+4)%11 == 0 and (x+5)%13 == 0

for i in xrange(1, 10**5):
    x = i*2
    if test(x):
        print ('Found: {}'.format(x))

