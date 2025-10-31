#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

x = np.linspace(0.001, 3.5, 5000)
# mathf = np.sin(1.0/x)
mathf = np.log2(x)

plt.plot(x, mathf , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
# plt.ylim([-1.0,4.0])
plt.ylim([-4.0,4.0])
plt.show()
