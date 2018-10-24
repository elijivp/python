# -*- coding: utf-8 -*-
"""
Created on Wed Aug 06 16:56:51 2014

@author: Elijah
"""

import ConfigParser
import Queue
import fileinput
import socket
import struct
import sys
import threading
import time

from imitators.IMIT_V1.formlayout import fedit

#datalist = [('Name', 'Paul'),
#             ('Age', 30),
#             ('Sex', [ 0, 'Male', 'Female']),
#             ('Size', 12.1),
#             ('Eyes', 'green'),
#             ('Married', True),
#             ]
  
#print "result:", fedit(datalist, title="Describe yourself", 
#                        comment="This is just an <b>example</b>.")

title = "Imitator SVS"

fed_start = [('Config', 'svsconfig.txt')]
res_start = fedit(fed_start, title, comment="Enter name of the config file")

if res_start == None:
    sys.exit(0)
    
configpath = res_start[0]

config = ConfigParser.ConfigParser()
try:
    config.read(configpath)
except ConfigParser.MissingSectionHeaderError, e:
    #raise WrongIniFormatError(`e`)
    sys.exit(1)


queueLock = threading.Lock()
workQueue = Queue.Queue(10)
exitFlag = False

class socktcp():
    def __init__(self, port, addr='127.0.0.1'):
        self.addr = (addr, port)
    
    def sock_connect(self, tryes=5):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(2)
        global exitFlag
        exctr = 0
        while exctr<tryes and not exitFlag:
            try:
                self.sock.connect(self.addr)
                print 'connection accepted'
                self.sock.settimeout(None)
                self.sock.setblocking(1)
                break
            except:
                print 'connection refused'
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
        mysock = socktcp(44000)
        if mysock.sock_connect():
            global exitFlag
            while not exitFlag:
                queueLock.acquire()
                if not workQueue.empty() and not exitFlag:
                    data = workQueue.get()
                    if data != '':
                        ds = mysock.sock_write(data)
                        print 'sended ', ds, ' bytes'
                    queueLock.release()
                else:
                    queueLock.release()
            mysock.sock_close()

class sockreadThread (threading.Thread):
    def run(self):
        mysock = socktcp(44001)
        if mysock.sock_connect():
            mysock.sock_timeout(1)
            global exitFlag
            while not exitFlag:
                priordata = ''
                try:
                    priordata = mysock.sock_read(4)
                except socket.timeout:
                    continue
                if len(priordata) > 0:
                    marker, = struct.unpack('<I', priordata)
                    if marker == 1:
                        print 'Precalc end received'
            mysock.sock_close()
        
swt = sockwriteThread()
swt.start()

time.sleep(0.05)

srt = sockreadThread()
srt.start()

po_ttr = 1000
po_ttm = 10000
po_precalc = False
po_iters = -1

po_targets = []

# SECDICT
def IMC_new_rgn(varlist, last):
    if last:
        datas = len(varlist)
        pads = 4*(10 - datas)
        d = struct.pack('<I', 1)
        d += struct.pack('<I', datas)
        for i in xrange(0, 4):
            for j in xrange(0, datas):
                d += struct.pack('<f', varlist[j][i])
            d += struct.pack(str(pads) + 'x')
        d += struct.pack('<I', varlist[0][4])    
        #print d
        queueLock.acquire()
        workQueue.put(d)
        queueLock.release()
        
def IMC_apriori_data(varlist, last):
    if last:
        global po_targets
        po_targets = varlist[:]
        datas = len(varlist)
        #d = ''
        d = struct.pack('<I', 2)
        targetstr = '<3d2f3II24x4x'
        for v in varlist:
            d += struct.pack(targetstr, v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8])
        pads = struct.calcsize(targetstr)*(100-datas)
        d += struct.pack(str(pads) + 'x')
        d += struct.pack('<I', datas)
        queueLock.acquire()
        workQueue.put(d)
        queueLock.release()

def FINISH(varlist, last):
    #return last, repr(varlist)
    if last:
        global po_ttr, po_ttm, po_precalc, po_iters
        po_ttr=varlist[0][0]
        po_ttm=varlist[0][1]
        po_precalc=varlist[0][2]
        po_iters=varlist[0][3]

# VALIDATOR
g_sections = []
for section in config.sections():
    seclist = section.split('#')
    dict_section = seclist[0]
    dict_number = 0
    if len(seclist) > 1:
        dict_number = seclist[1]

    if globals()[dict_section] == None:
        print 'Unknown section. Not found in globals'
        exitFlag = True
        sys.exit(0) 
    
    found = False        
    for g in g_sections:
        if g[0] == dict_section:
            g[1].append(section)
            found = True
            
    if not found:
        g_sections.append([dict_section, [section], []])


for g_section in g_sections:
    g_section[1].sort()
    for i in xrange(0, len(g_section[1])):
        section = g_section[1][i]
        fed = []
        for option in config.options(section):
            value = config.get(section, option)
            evvalue = None
            try:
                evvalue = eval(value)
            except (NameError, SyntaxError):
                evvalue = value
            #print option, value, type(value), evvalue, type(evvalue)
            fed.append((option, evvalue))
        res = fedit(fed, title, section)
        if res == None:
            exitFlag = True
            sys.exit(0)
            
        tmpiter = 0
        for option in config.options(section):
            config.set(section, option, res[tmpiter])
            tmpiter += 1
            
        
        g_section[2].append(res)
        globals()[g_section[0]](g_section[2], i == len(g_section[1])-1)
        
with open(configpath, 'wb') as configfile:
    config.write(configfile)
for line in fileinput.input(configpath, inplace=True):
    print line
    
if po_precalc:
    pass

tm_sec, tm_nsec = 0,0
while po_iters != 0:
    tm_sec += po_ttm/1000
    d = struct.pack('<III', 3, tm_sec, tm_nsec)
    targetstr = '<3d2fI'
    for t in po_targets:
        d += struct.pack(targetstr, t[0], t[1], t[2], t[3], t[4], t[5])
    pads = struct.calcsize(targetstr)*(100-len(po_targets))
    d += struct.pack(str(pads) + 'x')
    d += struct.pack('<I', len(po_targets))
    queueLock.acquire()
    workQueue.put(d)
    queueLock.release()
    if po_iters != -1:
        po_iters -= 1
    time.sleep(po_ttr/1000.0)
    
exitFlag = True
queueLock.acquire()
workQueue.put('')
queueLock.release()