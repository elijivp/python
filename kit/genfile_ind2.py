# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import array
from itertools import chain

JAR = 1
PK = 384
CHD = 3

ITERS = 10

f = open("files/ind2.dat", "w")

d = [[], [], []]
for x in xrange(ITERS):
  d[0] = np.linspace(0.0, 1.0, PK, False)
  d[1] = (np.sin(d[0]*np.pi)+1)/2.0
  d[2] = d[0][::-1]

  # overlist = zip(d[0], d[1], d[2])
  overlist = list(chain(*zip(d[0], d[1], d[2])))
  print len(overlist)
  array.array('f', overlist).tofile(f)

f.close()

# data = ''
# for i in xrange(0, ITERS):
#   data += struct.pack("<4f", i + 0.1, i + 0.2, i + 0.3, i + 0.4)
#
# try:
#   f = open("oh_generated.dat", "w")
#   f.write(data)
# finally:
#   f.close()

print "Finished"