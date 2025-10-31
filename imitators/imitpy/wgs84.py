# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 17:02:38 2014

@author: Elijah
"""

import utm


tmp, x, y = utm.LLtoUTM(23, 71, 41)
print tmp

for i in xrange(0, 10):
    print utm.UTMtoLL(23, y, x, tmp)
    x += 0.514*3600
    y += 0.514*3600

print utm.UTMtoLL(23, y, x, tmp)
