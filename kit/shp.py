#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

# h = 0
#
# x = np.linspace(1, 100000, 1001, True)
# y1 = 128 * (np.sqrt(np.log(x + 1 + h)) - np.sqrt(np.log(1 + h)))
# y2 = 147.5 * (np.sqrt(np.log(x/10.0 + 1 + h)) - np.sqrt(np.log(1 + h)))
#
# plt.plot(x, y1, "r")
# plt.plot(x, y2, "g")
# plt.xlabel(r'$x$')
# plt.ylabel(r'$f(x)$')
# plt.autoscale = False
# plt.xticks(x[::100])
# plt.yticks(np.arange(0,600,20))
#
# plt.show()

HGR = [(221, 0), (222, 1), (223, 10), (224, 100)]
for hgr in HGR:
  plt.subplot(hgr[0])
  h = hgr[1]
  x = np.linspace(1, 10000, 1001, True)
  y0 = 100 * (np.sqrt(np.log(x*10.0 + 1 + h)) - np.sqrt(np.log(1 + h)))
  y1 = 128 * (np.sqrt(np.log(x + 1 + h)) - np.sqrt(np.log(1 + h)))
  y2 = 147.5 * (np.sqrt(np.log(x/10.0 + 1 + h)) - np.sqrt(np.log(1 + h)))

  plt.plot(x, y0, "b")
  plt.plot(x, y1, "r")
  plt.plot(x, y2, "g")
  plt.xlabel(r'$x$')
  plt.ylabel('h = ' + str(h))
  plt.autoscale = False
  plt.xticks(x[::100])
  plt.yticks(np.arange(0,600,20))

plt.show()
