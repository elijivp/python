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
x = np.linspace(-10.0, 10.0, 5000)
coeffs = [ 0.05, 0.25, 0.5, 0.75, 1.0 ]

# decay = 2.0
# mathf = [ x + (c*decay*(0.25 - (x-0.5)**2)) for c in coeffs ]

decay = 2.0
# mathf = [ x + (c*decay*(0.25 - (x-0.5)**2)) for c in coeffs ]
# mathf = [ x - (c*decay*(0.25 - (x-0.5)**2)) for c in coeffs ]
# mathf = [ 5*c*(1.0 - 1.0/(1.0 + x - x**2)) for c in coeffs ]
mathf = [ 1/(((x)*(16))**2*c + 1) for c in coeffs ]

plt.plot(x, mathf[0] , 'r.')
plt.plot(x, mathf[1] , 'g.')
plt.plot(x, mathf[2] , 'b.')
plt.plot(x, mathf[3] , 'y.')
plt.plot(x, mathf[4] , 'k.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.ylim([0,1.2])
plt.show()

