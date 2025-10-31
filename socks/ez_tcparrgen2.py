# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""
import math
import socket
import struct
import time
import random
import array
import sys

HOST = '127.0.0.1'
PORT = 28000

print ('Connecting %s:%d' % (HOST, PORT) )

# data = array.array('f')
# data.append(random.random())
# data = data.tobytes()
# print(data)

CTR = 0
SLEEP = 0.1

ST = [ (1, 127, 401, 1.0, 0.5), (2, 127, 1, 1.0, 0.5), (3, 64, 401, 1.0, 0.5), (5, 64, 1, 1000000, 1000) ]

while True:
  try:
    serv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serv.bind((HOST, PORT))

    print('Waiting for connection %s:%d'%(HOST, PORT))
    serv.listen(1)
    s, saddress = serv.accept()
    serv.close()
    print('_______________CONNECTED: '+str(saddress))

    while True:
      tpl = ST[CTR % len(ST)]
      pref = struct.pack('<QQQQ', tpl[0], tpl[1], tpl[2], 1)
      # data = array.array('f', [random.random() for x in range(0, tpl[1]*tpl[2])])
      arr = [ random.normalvariate(tpl[3], tpl[4]) for x in range(0, tpl[1]*tpl[2]) ]
      arr[4] = math.nan
      data = array.array('f', arr)
      s.send(pref + data.tobytes())
      time.sleep(SLEEP)
      print('sended...')
      CTR += 1

  except BaseException as be:
    print (be)
  finally:
    s.close()
    time.sleep(1)
