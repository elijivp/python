# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import struct
import sys
import array

FILESIZE = 256*1024
ITERS = 2**8

f = open("rnd01.dat", "w")

for x in xrange(ITERS):
  dlist = np.random.sample(FILESIZE/ITERS)
  darray = array.array('f', dlist)
  darray.tofile(f)

f.close()

print "Finished"