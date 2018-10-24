import numpy as np
import matplotlib.pyplot as plt

q = 0
p = 5

grr = lambda x: x**3 + x**2 + x + 1/3.0

x = np.arange(-10, 10.1, 0.1)
y1 = x**3 + x**2 + x + 1/3.0
y2 = grr(x)

print grr(-1/3.0)

plt.plot(x, y1, "b")
plt.plot(x, y2, "r")
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
#plt.autoscale = False
plt.xticks(np.arange(-10,11,1))
#plt.yticks(np.arange(0,2,0.1))
plt.show()