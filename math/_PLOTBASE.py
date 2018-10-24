import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 1, 0.05)
y1 = 2**x
y2 = x + 1

plt.plot(x, y1, "r")
plt.plot(x, y2, "b")
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.autoscale = False
plt.xticks(np.arange(0,1,0.1))
plt.yticks(np.arange(0,2,0.1))
plt.show()