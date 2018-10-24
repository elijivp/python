#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

koef = 1000
firstlvl = 5000
rounds = 10
totallvl = 100

x = np.arange(-200, 200)
mathf = np.exp((-((x)**2))/40.0)

plt.plot(x, mathf , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.show()

print 'Rounds to WIN: ' + str(np.sum(mathf)/firstlvl * rounds)
print '20th lvl rounds: ' + str(mathf[20]/firstlvl * rounds)
print '40h lvl rounds: ' + str(mathf[40]/firstlvl * rounds)
print '60h lvl rounds: ' + str(mathf[60]/firstlvl * rounds)
print 'PreLast lvl rounds: ' + str(mathf[totallvl-2]/firstlvl * rounds)
print 'Last lvl rounds: ' + str(mathf[totallvl-1]/firstlvl * rounds)
