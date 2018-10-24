# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import os
import math

maxcycle = 10
a = [2,3]
for i in range(maxcycle):
    s = 1
    for x in a:
        s *= x
    print("{}; NEW = {}".format(a, s + 1))
    a.append(s + 1)
