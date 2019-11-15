#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

x = np.linspace(-5, 5, 100)
# mathf = x**(-1.5)
mathf = 1.0/(1.0 + np.exp(-x*2))

plt.plot(x, mathf , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
# plt.grid(1)
plt.autoscale = True
plt.ylim(-5, 5)
plt.yticks(np.arange(-5,5,0.5))
plt.show()

