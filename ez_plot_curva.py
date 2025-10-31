#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

koef = 1000
firstlvl = 5000
rounds = 10
totallvl = 100

# x = np.arange(-200, 200)
# mathf = np.exp((-((x)**2))/40.0)
x = np.linspace(0.0, 1.0, 100)

basa = 1.2 / (1 + 4.5*x) - 0.2
mathf = [ basa,
          1.0 - 1.22 / (1 + 4.5*(1 - x)) + 0.22,
          # (1.2/(x + 0.2) - 1)/4.5
          ((1.2 / (1 + 4.5*x) - 0.2) + 1.0 - x)/2,

          # (1.0 - 1.22 / (1 + 4.5*(1 - x)) + 0.22 + 1.0 - x)/2
          # (1.2 / (1 + 4.5*x) - 0.2)**2

          (1.22 - 1.22 / (1 + 4.5*(1 - x)))**3
         ]

color = [ 'r.', 'g.', 'b.', 'y.', 'k.' ]
for i in range(len(mathf)):
  plt.plot(x, mathf[i] , color[i])
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.ylim([0,1.2])
plt.show()


