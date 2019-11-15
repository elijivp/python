# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

import socket
import struct
import time
import random
import array
import sys

HOST = '192.168.56.151'
PORT = 22040

print ('Connecting %s:%d' % (HOST, PORT) )

# data = array.array('f')
# data.append(random.random())
# data = data.tostring()
# print data

CTR = 0
SAMPLES = 1000
SLEEP = 0.1
STRSSS = '<' + str(SAMPLES) + 'f'

while True:
  try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    print('_______________CONNECTED!!!!!!!!!!!')

    while True:
      data = array.array('f', [random.random() for x in xrange(0, SAMPLES)])
      s.send(data.tostring())
      time.sleep(SLEEP)
      print('sended...')

  except BaseException as be:
    print (be)
  finally:
    s.close()
    time.sleep(1)
