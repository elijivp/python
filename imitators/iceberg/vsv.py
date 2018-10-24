# -*- coding: utf-8 -*-
"""
Created on Mon Feb 16 15:13:02 2015

@author: Elijah
"""

from formlayout import fedit
from myparsers import *
import ConfigParser
import sys
import struct
import threading
import socket
import Queue
import fileinput
from types import *


queueLock = threading.Lock()
workQueue = Queue.Queue(10)
exitFlag = False

REMOTE = {'address':'127.0.0.1', 'port_to':12300, 'port_from':12301, 'maxcmdlen':1}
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

class sockwriteThread (threading.Thread):
    def run(self):
        mysock = socktcp(REMOTE['port_to'])
        if mysock.sock_connect():
            global exitFlag
            while not exitFlag:
                queueLock.acquire()
                if not workQueue.empty() and not exitFlag:
                    data = workQueue.get()
                    if data != '':
                        if len(data) < REMOTE['maxcmdlen']:
                            data += struct.pack(str(REMOTE['maxcmdlen'] - len(data)) + 'x')
                        ds = mysock.sock_write(data)
                        print 'sended ', ds, ' bytes'
                    queueLock.release()
                else:
                    queueLock.release()
            mysock.sock_close()
            
            
            
#swt = sockwriteThread()
#swt.start()


icetime = 16
volnenie = 0
vsv = []

depth = 0.0
vel = 1500.0
for i in xrange(0, 10):
    vsv.append(depth)
    vsv.append(vel)
    depth += 100.0
 

print vsv[0:len(vsv)]
#data = struct.pack('<16xII' + str(len(vsv)) + 'f' + str((512 - len(vsv))*4) + 'x' , volnenie, len(vsv), vsv)

print len(data)

queueLock.acquire()
workQueue.put(data)
queueLock.release() 