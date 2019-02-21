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
PORT = 22048

print ('Connecting %s:%d' % (HOST, PORT) )
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('', 20001))

# while True:
#     try:
#         s = socket(socket.AF_INET, socket.SOCK_STREAM)
#         s.connect((HOST, PORT))
#         break
#     except BaseException as be:
#         print (be)
#     finally:
#         time.sleep(1)
#
# print('_______________CONNECTED!!!!!!!!!!!')

CTR = 0
sendline = ''
with open("/home/elijah/Загрузки/output (4).nmea", "r") as nmeafile:
  for line in nmeafile:
    line = line[:-1]
    sendline += line
    if (CTR + 1) % 3 == 0:
      s.sendto(sendline, (HOST, PORT))
      print sendline
      sendline = ''
      time.sleep(1)

      # break
    CTR += 1

s.close()
