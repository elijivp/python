# -*- coding: utf-8 -*-
"""
Created on Fri Aug 23 15:09:28 2013

@author: Elijah
"""

import numpy as np
import struct
import sys

JAR = 1
PK = 4
CHD = 1

ITERS = 6

total = JAR*PK*CHD

data = ''
for i in xrange(0, ITERS):
    data += struct.pack("<4f", i + 0.1, i + 0.2, i + 0.3, i + 0.4)

try:
    f = open("oh_generated.dat", "w")
    f.write(data)
finally:
    f.close()

print "Finished"