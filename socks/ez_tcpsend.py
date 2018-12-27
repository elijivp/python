# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

# Echo server program
import socket
import struct
import time
import random
import sys

HOST = '192.168.56.151'
PORT = 22040

print ('Connecting %s:%d' % (HOST, PORT) )

CTR = 0
WDT = 1280
HGT = 1024
DPT = 3

gen = (chr(random.randint(0,255)) for x in xrange(0, WDT*HGT*DPT))

md = struct.pack('<4i2diiI', CTR, WDT, HGT, DPT, 0.0, 0.0, 33, 300, WDT*HGT*DPT)

while True:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        break
    except BaseException as be:
        print (be)
    finally:
        time.sleep(1)

print('_______________CONNECTED!!!!!!!!!!!')

d = ''.join(gen)
# mdd = md + struct.pack('<'+str(WDT*HGT*DPT)+'x')
mdd = md + d
s.send(mdd)
# s.send(d)
s.close()


