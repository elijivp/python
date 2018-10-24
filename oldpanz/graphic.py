# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

from pylab import *
import numpy as np
import matplotlib.ticker

base = 1388
prob = 1142

x = np.linspace(3.0, 3.4, 20)  # 100 evenly-spaced values from 0 to 50
y = x*base
yp = x*prob

xs = np.linspace(3.0, 3.4, 2000)  # 100 evenly-spaced values from 0 to 50
ys = xs*base
yps = xs*prob

#x = arange(2.8, 3.4, 0.02)

#y = [base*x , base*x*2]

#xx = [x, x]
fig = figure()
axes = fig.add_subplot (1, 1, 1)

plot(x, y, 'ro')
plot(x, yp, 'bo')
plot(xs, ys, ':k')
plot(xs, yps, ':k')

xlocator = matplotlib.ticker.IndexLocator(0.02, 0)
ylocator = matplotlib.ticker.IndexLocator(50, 0)

# Установим локатор для главных меток
axes.xaxis.set_major_locator (xlocator)
axes.yaxis.set_major_locator (ylocator)
axes.grid(1)

#ylim((2000,6000))

#ystep(100)
#set_autoscaley_on(False)
print (x + 0.02)*base - (x*base)

print 3.232*base

show()