# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

# Echo server program
import socket
import struct

udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
udp.bind(('', 20000))

#udp.settimeout(10)

while (1):
#for i in xrange(0, 10):
    #print random.random()*100
    data = udp.recvfrom(10)
    print data
    if data[0][0] == 'e':
        break
udp.close()