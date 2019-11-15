# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import array
from itertools import chain

JARCOEFFS = [ (2, 5, 7), (3, 7, 11), (2, 7, 19) ]
PK = 384
CHD = 3

ITERS = 1000

f = open("files/indN.dat", "w")

chd = [[], [], []]
for x in xrange(ITERS):
  mysin = np.linspace(0.0, 1.0, PK, False)
  for j in JARCOEFFS:
    chd[0] = (np.sin(mysin * np.pi * j[0] + x*0.01) + 1) / 2.0
    chd[1] = (np.sin(mysin * np.pi * j[1] + x*0.01) + 1) / 2.0
    chd[2] = (np.sin(mysin * np.pi * j[2] + x*0.01) + 1) / 2.0

    # overlist = zip(d[0], d[1], d[2])
    overlist = list(chain(*zip(chd[0], chd[1], chd[2])))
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