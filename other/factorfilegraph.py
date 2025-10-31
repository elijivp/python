#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

x = np.arange(-5, 1000, 1)
mathf = np.power(0.5, (x/20.0))
print (mathf)

plt.plot(x, mathf , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.show()