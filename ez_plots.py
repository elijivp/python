#!/usr/bin/python
# import numpy as np
# import matplotlib.pyplot as plt

import numpy as np
import matplotlib.pyplot as plt
import math
import random
import sys

x = np.arange(0, 1, 0.01)
y1 = np.sin(x*2*np.pi)
y2 = [ random.random() for i in xrange(len(x)) ]
y3 = np.sqrt(-2.0*np.log(x))

print y2

plt.plot(x, y1, ".r")
plt.plot(x, y2, ".g")
plt.plot(x, y3, "xb")
# plt.plot(x, y2, "b")
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.autoscale = False
plt.xticks(np.arange(0,1,0.1))
plt.yticks(np.arange(0,2,0.1))
plt.show()
