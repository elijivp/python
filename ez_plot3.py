#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

level = 2.0
maxx = 10.0
nc = 165
x = np.linspace(0.0, maxx, nc)
# mathf = (-1/(maxx/2)**2*(x-maxx/2)**2) + 1
# mathf = (-1/(maxx/2)**2*(x-maxx/2)**2) + 1.0
mathf = ( -(x*2.0/maxx-1.0)**2 + 1.0)
mathf = mathf*level
# maths = ( -(x*2.0/maxx-1.0)**2 + 1.0)/(nc*0.66666)
maths = ( -(x*2.0/maxx-1.0)**2 + 1.0)/(nc*0.66666)
maths = maths*level

mathx = np.sin(x-maxx/2)/(x-maxx/2)
mathx = mathx*level

print (np.sum(mathf), np.sum(maths))

plt.plot(x, mathf , 'r.')
plt.plot(x, maths , 'g.')
plt.plot(x, mathx , 'b.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.ylim([0,level + 0.2])
plt.show()
