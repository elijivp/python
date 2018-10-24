# import numpy as np
# import matplotlib.pyplot as plt
#
# x = np.arange(0, 40, 1)
# y1 = 0.5**(1.0/x)
# # y2 = x + 1
#
# plt.plot(x, y1, "r")
# # plt.plot(x, y2, "b")
# plt.xlabel(r'$x$')
# plt.ylabel(r'$f(x)$')
# plt.grid(1)
# plt.autoscale = False
# plt.xticks(np.arange(-2,40,2))
# plt.yticks(np.arange(0,2,0.1))
# plt.show()


#   float z0 = qSqrt(-2.0*qLn(*rnd1 + 0.0001f))*qCos(M_PI*2*(*rnd2));
#   float z1 = qSqrt(-2.0*qLn(*rnd1 + 0.0001f))*qSin(M_PI*2*(*rnd2));

import numpy as np
import matplotlib.pyplot as plt
import math
import random
import sys

FP = lambda x: np.sqrt(-2.0*np.log(x))

AP = lambda x: np.sqrt(-2.0*np.log(x))*np.sin(math.pi*x)

print(FP(0.0001))
print(FP(0.9999))
# print (np.sqrt(-2.0*np.log(0+0.0001)*np.sin(math.pi*2.0*0.99)))
#sys.exit(0)

x = np.arange(0, 1, 0.01)
# y1 = [ 0.5*np.sqrt(-2.0*np.log(random.random()+0.0001)*np.cos(math.pi*2.0*random.random())) + 0.1 for i in xrange(len(x))]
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
