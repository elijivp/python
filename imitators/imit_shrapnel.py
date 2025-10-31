# -*- coding: utf-8 -*-
"""
Created on Wed Aug 06 16:56:51 2014

Description:
    
Usage:
    Change cfg files, run. Follow type rules
    [INIT] [FINISH] or [END] section is not sendable!!
    [INIT] section must be FIRST!
@author: Elijah
"""

import ConfigParser
import fileinput
import os
import socket
import struct
import sys

from imitators.IMIT_V1.formlayout import fedit

switchDict = {bool: '?', int: 'i', float: 'f', str: 's'}

title = "UDP Sender"
configpath = 'imit_shrapnel.cfg'

if not os.path.exists(configpath):
    fed_start = [('Config', '.cfg')]
    res_start = fedit(fed_start, title, comment="Enter name of the config file")
    if res_start == None:
        sys.exit(0)
    configpath = res_start[0]

config = ConfigParser.ConfigParser()
try:
    config.read(configpath)
except ConfigParser.MissingSectionHeaderError, e:
    sys.exit(1)

initsectionname = 'INIT'
initfed = [('remoteaddr','192.168.56.151'),('remoteport', 33013),('prependsize', True),('doprintprevious', True)]
initfednames = [x[0] for x in initfed]
print config.sections()
if config.sections().count(initsectionname) == 1:
    initfed = []
    for option in initfednames:
        value = config.get(initsectionname, option)
        evvalue = None
        try:
            evvalue = eval(value)
        except (NameError, SyntaxError):
            evvalue = value
        #print option, value, type(value), evvalue, type(evvalue)
        initfed.append((option, evvalue))
    
initres = fedit(initfed, title, initsectionname)
if initres == None:
    sys.exit(0)
print initsectionname + ' SECTION: ', initres

REMOTEADDR = initres[0]
assert(type(REMOTEADDR) == unicode or type(REMOTEADDR) == str)

REMOTEPORT = initres[1]
assert(type(REMOTEPORT) == int)

DOPREPENDCALCSIZE = initres[2]
assert(type(DOPREPENDCALCSIZE) == bool)

DOPRINTPREVIOUSDATA = initres[3]
assert(type(DOPRINTPREVIOUSDATA) == bool)

config.remove_section(initsectionname)


try:
    udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp.bind(('', 0))
    
    previous = None
    for section in config.sections():
        fed = []
    #    if previous is not None and DOPRINTPREVIOUSDATA == False:
     #       fed.append(None, previous)
      #      fed.append(None, "______________")
        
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
            break
        print res
        tmpiter = 0
        for option in config.options(section):
            config.set(section, option, res[tmpiter])
            tmpiter += 1

        res = [x if type(x) is not unicode else x.encode('utf-8') for x in res]
        structstring = ''
        for r in res:
            if type(r) == float:
                structstring += 'f'
            elif type(r) == int:
                structstring += 'i'
            elif type(r) == bool:
                structstring += '?'
            elif type(r) == str:
                structstring += str(len(r)) + 's'
            else:
                print 'For field ', r, ' unexpected type', type(r)
                raise BaseException
                        
        if DOPREPENDCALCSIZE:
            size = struct.calcsize('<' + structstring)
            structstring = 'I' + structstring
            res.insert(0, size)
            
        structstring = '<' + structstring
        print structstring
        
        data = struct.pack(structstring, *res)
#        print 'Finally data: ', data

        udp.sendto(data, (REMOTEADDR, REMOTEPORT))
        print 'sended ', len(data), 'bytes'
        
except BaseException as ez:
    print 'OLOLO:', ez
finally:
    udp.close()

config.add_section(initsectionname)
for rslt in zip(initfednames, initres):
    config.set(initsectionname, str.upper(rslt[0]), rslt[1])
        
with open(configpath, 'wb') as configfile:
    config.write(configfile)
for line in fileinput.input(configpath, inplace=True):
    print line

print configpath, 'closed, exiting..'