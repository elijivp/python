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


masta = 3.494
modif = [[ 0.1, 1], [0.2, 1], [0.3, 1], [0.4, 1]]
colgr = ['g', 'y', 'r', 'b']

pkm = [1388, 1142]
grx = ['o', 's']

for m in xrange(0, 4):
    for n in xrange(0, 2):
        prob = masta*pkm[n]*modif[m][n]

        x = np.arange(0,10)#np.linspace(0, 9, 9)  # 100 evenly-spaced values from 0 to 50
        y = np.linspace(prob,prob,10)
        for i in xrange(0,10):
            y[i] = int(y[i-1] + y[i-1]*0.08 if i > 0 else prob)
            #y = base - base*x*(0.07)
    
        plot(x, y, colgr[m] + grx[n])
        
        print y

xlocator = matplotlib.ticker.FixedLocator(x)
#ylocator = matplotlib.ticker.IndexLocator(100, 0)
ylocator = matplotlib.ticker.FixedLocator(np.linspace(1000, 30000, 20, False))

# Установим локатор для главных меток
axes.xaxis.set_major_locator (xlocator)
axes.yaxis.set_major_locator (ylocator)
axes.grid(1)

#ylim((2000,6000))

#ystep(100)
#set_autoscaley_on(False)
#print (x + 0.02)*base - (x*base)

#print 3.232*base

show()