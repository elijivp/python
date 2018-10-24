import os
import math, random
import itertools
import numpy as np

NUMS = np.arange(1, 101)

# PCNT = 1

# pmts = tuple(itertools.permutations(NUMS))

# for i in xrange(0, PCNT):
ptn = np.random.permutation(NUMS)
print ptn

abr = ptn
c = 0

mainbranch = []
while abr != []:
    maxlen = 1

    hseq = [abr[0]]
    tail = abr[1:]
    while tail != []:
        branch = []
        if hseq[-1] < tail[0]:
            branch

        tail = tail[1:]


    abr = abr[1:]
    # print abr
    # c+= 1


# for d in xrange(0, len(NUMS) - 10):



#def random_permutation(iterable, r=None):
#     "Random selection from itertools.permutations(iterable, r)"
#     pool = tuple(iterable)
#     r = len(pool) if r is None else r
#     return tuple(random.sample(pool, r))
#
# ARR = "ABC"
#
# for i in range(0, 201):
#     #s = itertools.permutations(ARR)
#     print i, ": ", random_permutation(ARR)
