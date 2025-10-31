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
x = np.linspace(0.0, 50.0, 1000)
x1 = x/1.0
plt.plot(x, np.sin(x1)/x1 , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.ylim([0,1.2])
plt.show()



# # x = np.arange(-200, 200)
# # mathf = np.exp((-((x)**2))/40.0)
# x = np.linspace(0.0, 1.0, 100)
# coeffs = [ 0.0, 0.25, 0.5, 0.75, 1.0 ]
#
# # decay = 2.0
# # mathf = [ x + (c*decay*(0.25 - (x-0.5)**2)) for c in coeffs ]
#
# decay = 2.0
# mathf = [ x + (c*decay*(0.25 - 1.5*(x-0.6)**2)) for c in coeffs ]
#
# plt.plot(x, mathf[0] , 'r.')
# plt.plot(x, mathf[1] , 'g.')
# plt.plot(x, mathf[2] , 'b.')
# plt.plot(x, mathf[3] , 'y.')
# plt.plot(x, mathf[4] , 'k.')
# plt.xlabel(r'$x$')
# plt.ylabel(r'$f(x)$')
# plt.grid(1)
# plt.ylim([0,1.2])
# plt.show()
#
# print 'Rounds to WIN: ' + str(np.sum(mathf)/firstlvl * rounds)
# print '20th lvl rounds: ' + str(mathf[20]/firstlvl * rounds)
# print '40h lvl rounds: ' + str(mathf[40]/firstlvl * rounds)
# print '60h lvl rounds: ' + str(mathf[60]/firstlvl * rounds)
# print 'PreLast lvl rounds: ' + str(mathf[totallvl-2]/firstlvl * rounds)
# print 'Last lvl rounds: ' + str(mathf[totallvl-1]/firstlvl * rounds)
