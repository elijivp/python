# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import array
from itertools import chain

W = 2*np.pi*10000
PTS = 1000000

f = open("files/sin.dat", "w")

# for x in xrange(PTS):
mysin = np.linspace(0.0, 1.0, PTS, False)
data = (np.sin(mysin * W) + 1) / 2.0
array.array('f', data).tofile(f)

f.close()

print "Finished"