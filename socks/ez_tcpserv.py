# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

# Echo server program
import socket
import struct
import time
import sys

HOST = '127.0.0.1'
# HOST = '192.168.56.151'
PORT = 58001

while True:
  try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    sock.bind((HOST, PORT))
  except BaseException as be:
    print('1. ' + str(be))
    time.sleep(0.1)
    continue

  print('Waiting for connection %s:%d' % (HOST, PORT))

  sock.listen(1)
  s, saddress = sock.accept()
  sock.close()
  print('_______________CONNECTED: ' + str(saddress))
  try:
    # s.send(DATA)
    while True:
      readto = 1
      datatmp = s.recv(readto)
  except BaseException as be:
    print('2. ' + str(be))
  finally:
    s.close()
    print ('closed')

  time.sleep(1)
