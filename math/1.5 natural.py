# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import os


#
#           x + 1/x         =>          x**n + 1/x**n
#

x = 10
step = 0.1

v = 0
for i in range(0,1000):
    v_ = v
    v = x + 1.0/x

    n = round(v)
    #print("__ n = {}, v = {}".format(n,v))
    if abs(v - n) < 1e-12:
        break

    if i == 0:
        x += step
        continue

    n_ = round(v_)
    # if abs(v - n) < abs(v_ - n_):
    #     x += step
    # else:
    #     x -= step
    #     step = -step/2
    #     x += step
    if n*n_ > 0:
        if abs(v - n) < abs(v_ - n_):
            x += step
        else:
            x -= step
            step = -step/2
            x += step
    else:
        step = -step/2

    print("{}: {} ({}) {}".format(i, v, n, step))
# print(a)

print("E1 Finished: x = {}; x + 1/x = {}".format(x, x+1/x))

for i in [2,3,4,5,6,7,8]:
    print("x**{} + 1/x**{} = {}".format(i, i, x**i + 1/x**i))

