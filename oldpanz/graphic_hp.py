# -*- coding: utf-8 -*-
"""
Created on Tue Sep 17 17:29:35 2013

@author: Elijah
"""

from pylab import *
import numpy as np
import matplotlib.ticker

fig = figure()
axes = fig.add_subplot (1, 1, 1)

base = 19928
rc = 2
colgr = ['ro', 'go', 'bo', 'yo']


x = np.arange(0,10)#np.linspace(0, 9, 9)  # 100 evenly-spaced values from 0 to 50
y = np.linspace(0,0,10)
for i in xrange(0,10):
    y[i] = y[i-1] - y[0]*0.07 if i > 0 else base
    #y[i] = (base[m] if i == 0 else y[i-1] - y[1]*0.07 if i > 1 else y[0] - y[0]*0.07)

print y + base*(rc*0.027 + 0.1)
