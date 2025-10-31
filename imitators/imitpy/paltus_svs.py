#!/usr/bin/python
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 06 16:56:51 2014

@author: Elijah
"""

from formlayout import fedit
import ConfigParser
import sys
import struct
import threading
import socket
import Queue
import fileinput
import time
import utm
import math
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

fed_start = [('Config', 'svsconfig2.txt')]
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

class target():
    str_apriori = '<3d2f3II32x4x'
    str_tracking = '<3d2fI'
    def __init__(self, lat, lng, depth, course, vel, ind, ind_net, db_id, rel):
        self.lat, self.lng = lat, lng
        self.un, self.x, self.y = utm.LLtoUTM(23, lat, lng)
        self.depth = depth
        self.course, self.vel = course, vel
        self.desc = (ind, ind_net, db_id, rel)
    def move(self, dt):
        S = (0.514*self.vel*dt)
        A = -self.course#(math.pi/2.0 - self.course)
        self.x += S*math.sin(A)
        self.y += S*math.cos(A)
        self.lat, self.lng = utm.UTMtoLL(23, self.y, self.x, self.un) 
        
    @staticmethod
    def size_apriori():
        return struct.calcsize(target.str_apriori)
    def pack_apriori(self):
        return struct.pack(target.str_apriori, self.lng, self.lat, self.depth, self.course, self.vel, self.desc[0], self.desc[1], self.desc[2], self.desc[3])
    @staticmethod
    def size_tracking():
        return struct.calcsize(target.str_tracking)
    def pack_tracking(self):
        return struct.pack(target.str_tracking, self.lng, self.lat, self.depth, self.course, self.vel, self.desc[0])
    def __repr__(self):
        return "(%d: %f:%f; %f, %f)" % (self.desc[0], self.lat, self.lng, self.course, self.vel)
        

class socktcp():
    def __init__(self, port, addr='192.168.56.17'):
        self.addr = (addr, port)
    
    def sock_connect(self, tryes=7):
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
            
#po_precalcvalue = False
po_precalccond = threading.Condition()
po_precalccond.value = False
po_targets = []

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
#                        global po_precalcvalue
                        global po_precalccond
                        po_precalccond.acquire()
                        po_precalccond.value = True
                        po_precalccond.notify()
                        po_precalccond.release()
                    elif marker == 2:
                        waitingstr = '<i16s6fI'
                        waitingsize = struct.calcsize(waitingstr)
                        maindata = mysock.sock_read(waitingsize)
                        movid, timemark, f0, f1, f2, f3, f4, f5, ftype = struct.unpack(waitingstr, maindata)
                        global po_targets
                        if ftype == 9:
                            print 'recomendation for ' + str(movid) + ' received'
                            for x in xrange(0, len(po_targets)):
                                if po_targets[i].desc[0] == movid:
                                    po_targets[i].vel = f0
                                    po_targets[i].depth = f1
                                    po_targets[i].course = f2
                                    print 'recomendation applyed for ' + str(po_targets[i])
                    else:
                        print 'Marker received: ', marker
            mysock.sock_close()
        
swt = sockwriteThread()
swt.start()

time.sleep(0.05)

srt = sockreadThread()
srt.start()

po_ttr = 50000
po_ttm = 60000
po_precalc = True
po_iters = -1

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
        for v in varlist:
            po_targets.append(target(v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8]))
        print po_targets
        d = struct.pack('<I', 2)
#        targetstr = '<3d2f3II24x4x'
#        for v in varlist:
#            d += struct.pack(targetstr, v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8])
        for t in po_targets:
            d += t.pack_apriori()
        pads = target.size_apriori()*(100-len(po_targets))
        d += struct.pack(str(pads) + 'x')
        d += struct.pack('<I', len(po_targets))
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
    print 'waiting for precalc...'
    po_precalccond.acquire()
    while not po_precalccond.value and not exitFlag:
        po_precalccond.wait(0.2)
    po_precalccond.release()
    print 'precalc received...'
else:
    print 'starting work without precalc'

tm_sec, tm_msec, tm_minutes, tm_1 = 0, 0, -180, 1
while not exitFlag:
    tm_sec += po_ttm/1000
    tm_msec += po_ttm%1000
    if tm_msec > 1000:
        tm_sec += 1
        tm_msec -= 1000
    for t in po_targets:
        t.move(po_ttm/1000.0)
        print t
    
    d = struct.pack('<Iqhhh2x', 3, tm_sec, tm_msec, tm_minutes, tm_1)
    for t in po_targets:
        d += t.pack_tracking()
    pads = target.size_tracking()*(100-len(po_targets))
    d += struct.pack(str(pads) + 'x')
    d += struct.pack('<I4x', len(po_targets))
    queueLock.acquire()
    workQueue.put(d)
    queueLock.release()
    if po_iters != -1:
        po_iters -= 1
    if po_iters != 0:
        time.sleep(po_ttr/1000.0)
    else:
        exitFlag = True
    
queueLock.acquire()
workQueue.put('')
queueLock.release()
