# -*- coding: utf-8 -*-
"""
Created on Tue Sep 17 17:29:35 2013

@author: Elijah
"""

from pylab import *
import numpy as np
import matplotlib.ticker

#fig = figure()
#axes = fig.add_subplot (1, 1, 1)

m = 5644#3512
h = 23535#11860

masta =  m/(1 + 8*0.018 + 0.05)
hp = h/(1 + 3*0.027 + 0.1)

#masta = 2905
#hp = 9696

base = [ masta, hp ]
ammodif = [ 0.05, 0.1 ]
runmodif = [ 0.018, 0.027 ]
colgr = ['g', 'y', 'r', 'b']

tckmodif = [ 3.4, 11.7 ]
kolvo = [ 0, 1, 5, 0 ]

grx = ['o', 's']

print 'basic values: masta = ' + str(masta) + ', hp = ' + str(hp) + '\n one rune masta = ' + str(masta*runmodif[0])  + '\n one rune hp = ' + str(hp*runmodif[1])

for n in xrange(0, 2):
    purebase = base[n]
    print 'base = ' + str(base[n]) + ', purebase = ' + str(purebase)
        
    x = np.arange(0,12)#np.linspace(0, 9, 9)  # 100 evenly-spaced values from 0 to 50
    y = np.linspace(0.0,0.0,12)
    for i in xrange(0,12):
        y[i] = purebase + purebase*ammodif[n] + purebase*runmodif[n]*float(i)
    
    print y