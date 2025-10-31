#!/usr/bin/python
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 06 16:56:51 2014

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
#datalist = [('Name', 'Paul'),
#             ('Age', 30),
#             ('Sex', [ 0, 'Male', 'Female']),
#             ('Size', 12.1),
#             ('Eyes', 'green'),
#             ('Married', True),
#             ]
  
#print "result:", fedit(datalist, title="Describe yourself", 
#                        comment="This is just an <b>example</b>.")

g_TITLE = "- Changer -"

fed_start = [('Connection', 'connection.cfg'), ('Output', 'output.txt'), ('Input', 'input.txt')]
res_start = fedit(fed_start, g_TITLE, comment="Enter names of the config files:")
if res_start == None:
    sys.exit(0)
    
REMOTE = {'address':'127.0.0.1', 'port_to':12300, 'port_from':12301, 'maxcmdlen':64}
pathSRV = res_start[0]
configSRV = ConfigParser.ConfigParser()
try:
    configSRV.read(pathSRV)
    for r in REMOTE.keys():
        v = configSRV.get("REMOTE", r)
        if type(REMOTE[r]) is StringType:
            REMOTE[r] = v
        else:
            REMOTE[r] = eval(v)
        #REMOTE.update(r = configSRV.get("REMOTE", r))
except ConfigParser.MissingSectionHeaderError, e:
    sys.exit(1)
except (ConfigParser.NoOptionError, ConfigParser.NoSectionError):
    fedSRV = REMOTE.items()
    resultSRV = fedit(fedSRV, g_TITLE, comment="Enter connection parameters:")
    if resultSRV == None:
        sys.exit(0)      
    if not configSRV.has_section("REMOTE"):
        configSRV.add_section("REMOTE")
    resultiter = iter(resultSRV)
    for r in REMOTE:
        REMOTE[r] = resultiter.next()
        configSRV.set("REMOTE", r, REMOTE[r])
    with open(pathSRV, 'wb') as configfile:
        configSRV.write(configfile)
    for line in fileinput.input(pathSRV, inplace=True):
        print line
#print REMOTE

pathINPUT = res_start[2]
configINPUT = ConfigParser.ConfigParser()
INPUT_KEYTYPE = 'i'
INPUT = dict()
try:
    configINPUT.read(pathINPUT)
    if configINPUT.has_option("KEYS", "key"):
        INPUT_KEYTYPE = configINPUT.get("KEYS", "key")
    for option in configINPUT.options("KEYS"):
        sst = configINPUT.get("KEYS", option)
        num = ''
        for s in sst:
            if not (num + s).isdigit():
                break
            num += s
        if len(num) > 0:
            INPUT[int(num)] = (option, sst[len(num):])
except ConfigParser.Error, e:
    pass
#print INPUT

configpath = res_start[1]
config = ConfigParser.ConfigParser()
try:
    config.read(configpath)
except ConfigParser.MissingSectionHeaderError, e:
    sys.exit(1)

queueLock = threading.Lock()
workQueue = Queue.Queue(10)
exitFlag = False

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
            

class sockreadThread (threading.Thread):
    def run(self):
        mysock = socktcp(REMOTE['port_from'])
        if mysock.sock_connect():
            mysock.sock_timeout(1)
            global exitFlag
            while not exitFlag:
                try:
                    priordata = mysock.sock_read(REMOTE['maxcmdlen'])
                    if len(priordata) > 0:
                        key, = struct.unpack(INPUT_KEYTYPE, priordata)
                        priordata = priordata[struct.calcsize(INPUT_KEYTYPE):]
                        if key in INPUT:
                            print 'Received ' + INPUT[key][0] + ' with data: ', 
                            '' if len(priordata) == 0 else struct.unpack(INPUT[key][1], priordata[:struct.calcsize(INPUT[key][1])])
                        else:
                            print 'Received unknown message with key ', key
                        
                except socket.timeout:
                    continue
            mysock.sock_close()
        
swt = sockwriteThread()
swt.start()

srt = sockreadThread()
srt.start()
   
#def PARSE(varlist):
#    print varlist
#    data = ''
#    for v in varlist:
#        if v[0] == 's':
#            dstr = '<' + str(len(v[1])) + 's'
#        else:
#            dstr = '<' + v[0]
#        data += struct.pack(dstr, v[1])
#    queueLock.acquire()
#    workQueue.put(data)
#    queueLock.release() 
    
# VALIDATOR
class field():
    def __init__(self, name='', value=None, stype=None, hidden=False):
        self.name = name
        self.value = value
        self.stype = stype
        self.hidden = hidden
        self.instance = 0
        
    def __repr__(self):
        return self.name + '('+ str(self.value) + ',' + str(self.stype) + ',' + str(self.hidden) + ',' + str(self.instance) + ')'
        

class fedlist():
    def __init__(self):
        self.list = []
        self.instance = 0
        
    def incinstance(self):
        self.instance += 1
        
    def merge(self, field):
        field.instance = self.instance
        for i in xrange(0, len(self.list)):
            if self.list[i].name == field.name:
                if self.list[i].value == field.value and self.list[i].stype == field.stype and self.list[i].hidden == field.hidden:
                    pass
                else:
                    self.list[i] = field
                return
        self.list.append(field)
        
    def tofed(self):
        res = []
        for f in self.list:
            if not f.hidden:
                res.append((unicode(f.name) if f.instance == self.instance else '[ ' + unicode(f.name) + ' ]', f.value))
        return res
        
    def toconfig(self):
        res = []
        for f in self.list:
            if f.instance == self.instance:
                if f.stype == None:
                    res.append((f.name, f.value))
                else:
                    res.append((f.stype + ('_' if not f.hidden else '#') + f.name, f.value))
        return res
        
    def values(self):
        return [f.value for f in self.list]
        
    def parse(self):
        data = ''
        for f in self.list:
            if 's' in f.stype:
                data += struct.pack('<' + str(len(f.value)) + 's', str(f.value))
            else:
                data += struct.pack('<' + f.stype, f.value)
        return data
    
    def update(self, fed):
        fediter = iter(fed)
        for i in xrange(0, len(self.list)):
            if not self.list[i].hidden:
                newvalue = fediter.next()
                if self.list[i].value != newvalue:
                    self.list[i].value = newvalue
                    self.list[i].instance = self.instance
                
    def __repr__(self):
        return str(self.instance) + ': ' + str(self.list)
            
        
history = {}
for section in config.sections():
    seclist = section.split('#')
    dict_section = seclist[0]
    dict_number = 0
    if len(seclist) > 1:
        dict_number = seclist[1]

    flist = fedlist()
    if dict_section in history:
        flist = history[dict_section]
        flist.incinstance()

    for option in config.options(section):
        f = field()
        value = config.get(section, option)
        try:
            f.value = eval(value)
        except (NameError, SyntaxError):
            f.value = value
        opt_list = option.split('_')
        if len(opt_list) > 1:
            f.stype, f.name = opt_list[0], opt_list[1]
        opt_list = option.split('#')
        if len(opt_list) > 1:
            f.hidden, f.stype, f.name = True, opt_list[0], opt_list[1]
            
        flist.merge(f)
    print flist
    
    fed = flist.tofed()
    res = []
    if len(fed) > 0:
        res = fedit(fed, g_TITLE, section)
        if res == None:
            exitFlag = True
            sys.exit(0)

    flist.update(res)
        
    secup = flist.toconfig()
    for option in config.options(section):
        config.remove_option(section, option)
    for s in secup:
        config.set(section, s[0], s[1])

    data = ''        
    if dict_section in globals():
        data = globals()[dict_section](res)
    else:
        data = flist.parse()
    
    queueLock.acquire()
    workQueue.put(data)
    queueLock.release() 
    
    if not dict_section in history:
        history[dict_section] = flist
        
if len(config.sections()) > 0:
    with open(configpath, 'wb') as configfile:
        config.write(configfile)
    for line in fileinput.input(configpath, inplace=True):
        print line
    
exitFlag = True
queueLock.acquire()
workQueue.put('')
queueLock.release()