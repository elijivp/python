import numpy as np
import matplotlib.pyplot as plt

q = 0

p = 5


x = np.arange(-2, 2.1, 0.1)
y1 = x**3 + p*x + q
y2 = x**3 - p*x + q

plt.plot(x, y1, "b")
plt.plot(x, y2, "r")
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
#plt.autoscale = False
plt.xticks(np.arange(-10,11,1))
#plt.yticks(np.arange(0,2,0.1))
plt.show()