# -*- coding: utf-8 -*-
"""
Created on Tue Dec 09 17:01:11 2014

@author: Elijah
"""

import sys
import struct
import threading
import socket
import Queue
import numpy as np
from types import *

exitFlag = False

REMOTE = {'address':'192.168.56.150', 'port':6340}
class socktcp():
    def __init__(self, port, addr=REMOTE['address']):
        self.addr = (addr, port)
    
    def sock_connect(self, tryes=5):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(10)
        global exitFlag
        exctr = 0
        while exctr<tryes and not exitFlag:
            try:
                self.sock.connect(self.addr)
                print 'connection accepted by ' + str(self.addr)
                self.sock.settimeout(None)
                self.sock.setblocking(1)
                break
            except:
                print 'connection refused by ' + str(self.addr)
                exctr += 1
        return exctr < tryes and not exitFlag
        
    def sock_server(self):
        serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        serversocket.bind((socket.gethostname(), REMOTE['port']))
        serversocket.listen(1)
        (self.sock, address) = serversocket.accept()
        
    def sock_timeout(self, to=None):
        self.sock.settimeout(to)
            
    def sock_write(self, data):
        return self.sock.send(data)
        
    def sock_read(self, size):
        return self.sock.recv(size)
        
    def sock_close(self):
        self.sock.shutdown(socket.SHUT_RDWR)
        self.sock.close()
        
        
while 1:       
    mysock = socktcp(REMOTE['port'])
    mysock.sock_server()
    mysock.sock_timeout(1)
    print 'Connected'
    
    
    VOCA = { 0xCBAE7F01: 0xAECBFD02, 0xCBAEBF02: 0xAECBFC03 }
    
    priordata = ''
    while not exitFlag:
        try:
            priordata += mysock.sock_read(4 - len(priordata))
        except socket.timeout:
            continue
            
        if (len(priordata) == 0):
            print 'Closed, reconnecting'
            break
        
        key, = struct.unpack('<I', priordata)
        print 'Received: ', hex(key)
    
        if key in VOCA:
            print 'Found in VOCA'
            mysock.sock_write(str(VOCA[key]))
        else:
            print 'Not found in VOCA'
        
        priordata = ''
        
        
    mysock.sock_close()