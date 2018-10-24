# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

# Echo server program
import socket
import struct
import time

HOST = '192.168.56.138'
PORT = 22001

print ('Connecting %s:%d' % (HOST, PORT) )

navSTR = '<10s'
print(struct.calcsize(navSTR))
navData = 'abcdefghij'

print(navData.encode('utf-8'))
DATA = struct.pack(navSTR, navData.encode('utf-8'))

while True:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        
        print('_______________CONNECTED!!!!!!!!!!!')
        
        #s.send(DATA)
        while True:
            data = s.recv(4)
            nextsize, = struct.unpack('<i', data)
            print ('_____head received (need %d)' % nextsize)
            readed = 0
            passdata = b''
            while readed < nextsize:
                datatmp = s.recv(nextsize - readed)
                passdata += datatmp
                readed += len(passdata)
            print ('___doreaded %d' % len(passdata))
            shrapcount = 0
            if readed > 0:
                shrapcount, = struct.unpack('<i', passdata[:4])
            print ('__shrapcount %d' % shrapcount)
    except BaseException as be:
        print (be)
    finally:
        s.close()
    time.sleep(1)
