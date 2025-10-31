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

HOST = '127.0.0.1'
PORT = 58100

print ('Connecting %s:%d' % (HOST, PORT) )

while True:
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  try:
    s.connect((HOST, PORT))

    print('_______________CONNECTED!!!!!!!!!!!')
    break
  except BaseException as be:
    print (be)
  time.sleep(1)

md = struct.pack('<III4I', 28, 0, 0, 1, 2, 3, 4)
s.send(md)

time.sleep(1)

print('Data sended.')
s.close()



