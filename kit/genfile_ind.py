# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import struct
import sys
import array

JAR = 1
CHD = 3
PK = 384

ITERS = 10

f = open("files/ind1.dat", "w+")

d = [[], [], []]
for x in xrange(ITERS):
  d[0] = np.linspace(0.0, 1.0, PK, False)
  d[1] = np.sin(d[0]*np.pi)
  d[2] = d[0][::-1]

  for c in xrange(len(d)):
    array.array('f', d[c]).tofile(f)

f.close()

print "Finished"