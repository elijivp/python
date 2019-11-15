#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

x = np.linspace(1, 10000, 101, True)
y1 = np.sqrt(np.log(1000 + 1 + x)) - np.sqrt(np.log(1 + x))
plt.plot(x, y1, "r")
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.autoscale = False
plt.xticks(x[::10])
plt.yticks(np.arange(0,60,2))
plt.show()
