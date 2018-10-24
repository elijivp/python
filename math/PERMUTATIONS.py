
import os
import math, random
import itertools

def random_permutation(iterable, r=None):
    "Random selection from itertools.permutations(iterable, r)"
    pool = tuple(iterable)
    r = len(pool) if r is None else r
    return tuple(random.sample(pool, r))

ARR = "ABC"

for i in range(0, 201):
    #s = itertools.permutations(ARR)
    print i, ": ", random_permutation(ARR)
