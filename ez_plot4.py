#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

maxx = 2*math.pi
nc = 1000
x = np.linspace(0.0, maxx, nc)

ffn = lambda x: 1.0/(x*x + 1)


# mathf = (ffn(np.sin(x))+ffn(np.cos(x)))/(np.cos(x) * np.sin(x))
mathf = (np.tan(x))

plt.plot(x, mathf , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
# plt.ylim([0,level + 0.2])
plt.show()
