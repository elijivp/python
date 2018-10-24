# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 18:27:35 2014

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

REMOTE = {'address':'192.168.56.106', 'port':15350}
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
        
    def sock_timeout(self, to=None):
        self.sock.settimeout(to)
            
    def sock_write(self, data):
        return self.sock.send(data)
        
    def sock_read(self, size):
        return self.sock.recv(size)
        
    def sock_close(self):
        self.sock.shutdown(socket.SHUT_RDWR)
        self.sock.close()
        

class sockreadThread (threading.Thread):
    def run(self):
        mysock = socktcp(REMOTE['port'])
        if mysock.sock_connect():
            mysock.sock_timeout(1)
            global exitFlag
            cycle = 0
            while not exitFlag:
                try:
                    priordata = mysock.sock_read(4)                        
                except socket.timeout:
                    continue
                
                if len(priordata) == 4:
                    key, = struct.unpack('<i', priordata)
                    if key == 1:
                        print 'Main data received: '
                        waitedsize = 16
                        data = ''
                        while len(data) < waitedsize:
                            data += mysock.sock_read(waitedsize - len(data))
                        print 'SordSync'
                        arrSizes = [0, 0, 0, 0]
                        arrValues = []                        
                        for i in xrange(0, 4):
                            arrSizes[i], = struct.unpack('<I', mysock.sock_read(4))
                            waitedsize = arrSizes[i]*4
                            print 'Need data of size ', waitedsize
                            data = ''
                            while len(data) < waitedsize:
                                data += mysock.sock_read(waitedsize - len(data))
                            print 'Received data of size ', len(data)
                            arrValues.append(struct.unpack('<' + str(arrSizes[i]) + 'f', data))
                        #print arrSizes
                        #print arrValues
                        print 'Cycle: ', cycle, '; Min = ', np.min(arrValues[0]), '; Max = ', np.max(arrValues[0])
                        waitedsize = 160
                        data = ''
                        while len(data) < waitedsize:
                            data += mysock.sock_read(waitedsize - len(data))
                        print 'ASC received'
                        
                        waitedsize = 4
                        data = ''
                        while len(data) < waitedsize:
                            data += mysock.sock_read(waitedsize - len(data))
                        ready, = struct.unpack('<I', data)
                        print 'LUPA status: ', ready
                        if ready > 0:
                            waitedsize = 5*4
                            data = ''
                            while len(data) < waitedsize:
                                data += mysock.sock_read(waitedsize - len(data))
                            
                            print struct.unpack('<5i', data)
                            
                            lupaSizes = [0, 0, 0, 0]
                            lupaValues = []                
                            for i in xrange(0, 4 if ready == 2 else 1):
                                lupaSizes[i], = struct.unpack('<I', mysock.sock_read(4))
                                waitedsize = lupaSizes[i]*4
                                print 'Need data of size ', waitedsize
                                data = ''
                                while len(data) < waitedsize:
                                    data += mysock.sock_read(waitedsize - len(data))
                                print 'Received data of size ', len(data)
                                lupaValues.append(struct.unpack('<' + str(lupaSizes[i]) + 'f', data))
                            print lupaSizes
                            print 'LUPA: ', cycle, '; Min = ', np.min(lupaValues[0]), '; Max = ', np.max(lupaValues[0])
                            #if ready == 1:
                             #   print lupaValues[0]
                        
                        cycle += 1
                    elif key == 2:
                        print 'OVR received: '
                        arrSizes = [0, 0, 0, 0, 0]
                        arrValues = []                        
                        sopr = 'iffii'
                        data = ''
                        waitedsize = struct.calcsize(sopr)
                        while len(data) < waitedsize:
                            data += mysock.sock_read(waitedsize - len(data))
                        print struct.unpack(sopr, data)
                        for i in xrange(0, 5):
                            arrSizes[i], = struct.unpack('<I', mysock.sock_read(4))
                            waitedsize = arrSizes[i]*4
                            print 'Need data of size ', waitedsize
                            data = ''
                            while len(data) < waitedsize:
                                data += mysock.sock_read(waitedsize - len(data))
                            print 'Received data of size ', len(data)
                            arrValues.append(struct.unpack('<' + str(arrSizes[i]) + 'f', data))
                        #print arrSizes
                        #print arrValues
                        print 'Cycle: ', cycle, '; Min = ', np.min(arrValues[0]), '; Max = ', np.max(arrValues[0])
                        cycle += 1
                    elif key == 3:
                        print 'SYNC received'
                        waitedsize = 128
                        data = ''
                        while len(data) < waitedsize:
                            data += mysock.sock_read(waitedsize - len(data))
                    else:
                        print 'Received unknown message with key ', key
            mysock.sock_close()
            
            
srt = sockreadThread()
srt.start()