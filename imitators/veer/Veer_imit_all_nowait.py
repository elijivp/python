from socket import *
import struct
from random import seed, random
from time import sleep
from thread import *
from copy import copy
import math

seed()

udp = socket(AF_INET, SOCK_DGRAM)
udp.bind(('', 0x1E00))

udp.settimeout(10)

pribor6 = ('192.168.56.92')
dataaddr = (pribor6, 0xBE00)
cmdhaddr = (pribor6, 0x2525)

blocks = 360
obzor = 600*120
scales = [0, 100, 200, 400, 600, 800]
scalop = [0, 3, 6, 12, 18, 24]

class VRMP:
    def __init__(self):
        self.izl = 2
        self.kol = 1
        self.scale = 1
        self.pow = 1
        self.type = 1
        self.time = 1
        self.raywidth = 1
        self.raylook = 1
        self.filter = 1
        self.reserv1 = 0
        self.reserv2 = 0
        self.reserv3 = 0
    def pack(self):
        return struct.pack('12h', self.izl, self.kol, self.scale, self.pow, self.type, self.time, self.raywidth, self.raylook, self.filter, self.reserv1, self.reserv2, self.reserv3)
    def unpack(self, s):
        vrcpy = VRMP()
        vrcpy.directunpack(s)
        if vrcpy.izl: self.izl = vrcpy.izl
        if vrcpy.kol: self.kol = vrcpy.kol
        if vrcpy.scale: self.scale = vrcpy.scale
        if vrcpy.pow: self.pow = vrcpy.pow
        if vrcpy.type: self.type = vrcpy.type
        if vrcpy.time: self.time = vrcpy.time
        if vrcpy.raywidth: self.raywidth = vrcpy.raywidth
        if vrcpy.raylook: self.raylook = vrcpy.raylook
        if vrcpy.filter:  self.filter = vrcpy.filter
    def directunpack(self, s):
        (self.izl, self.kol, self.scale, self.pow, self.type, self.time, self.raywidth, self.raylook, self.filter, self.reserv1, self.reserv2, self.reserv3) = struct.unpack('12h', s)    
    def __str__(self):
        return 'E = ' + str(self.izl) + 'x' + str(self.kol) + ' on scale ' + str(self.scale)

vrmp = VRMP()
work = VRMP()
lock = allocate_lock()

tgt_asc = [-1 for tgt in xrange(18)]
tgt_activity = [1 for tgt in xrange(18)]
tgt_dist = [0 for tgt in xrange(18)]
tgt_pk = [0 for tgt in xrange(18)]
beauto = 2
def cmdhandler():
    global vrmp
    global tgt_asc
    global tgt_activity
    global tgt_dist
    global tgt_pk
    global beauto
    
    contflag = 1    
    while contflag:
        s = socket(AF_INET, SOCK_STREAM)
        s.settimeout(300)
        try:
            s.connect(cmdhaddr)
        except:
            s.close()
            continue
    
        while 1:
            #s.send(cmd)
            try:
                cmd = s.recv(64)
            except:
                break
            backpart = len(cmd) - 4
            if backpart <= 0:
                break
            (code, content) = struct.unpack('<I'+str(backpart)+'s', cmd)
            if code == 0xC0E00000:
                cmd = struct.pack('<I'+str(backpart)+'s', 0xA0E00000, content)
                try:
                    s.send(cmd)
                except:
                    break
            elif code == 0xC0000000:
                lock.acquire()
                vrmp.unpack(content[:24])
                lock.release()
            elif code == 0xC0100000:
                (tauto, ttnum, ttskol, ttscale, ttsmpl, ttpk, reserv, ttavp) = struct.unpack('<HHHHffHH', content[:20])
                lock.acquire()
                if tauto == 0:
                    for tgt in xrange(18):
                        disttosmpl = (tgt_dist[tgt]/scales[ttscale])*600
                        if (disttosmpl - 30 < ttsmpl) and (disttosmpl + 30 > ttsmpl) and (tgt_pk[tgt]-4 <= ttpk) and (tgt_pk[tgt]+4 >= ttpk):
                            tgt_asc[ttnum] = tgt
                            break
                else:
                    beauto = tauto
                lock.release()            
        s.close()
        
start_new_thread(cmdhandler, ())

hedsend_header = 0xBE00
hedsend_packid = 0
hedsend_packcount = obzor/blocks+2
packstring = '<2H'+str(blocks)+'f'
hedsend_packsize = struct.calcsize(packstring)

veer = [[0 for col in xrange(600)] for row in xrange(120)]

packasc = '<2H4H2I8f3f2H3f'
hedasc_packsize = struct.calcsize(packasc)
print 'asc size = ' + str(hedasc_packsize)

next_tgt_dist = [random()*400 + 50 for tgt in xrange(18)]
next_tgt_pk = [8 + tgt*6 for tgt in xrange(18)]
#next_tgt_dist = [tgt*20 for tgt in xrange(18)]
#next_tgt_pk = [30 for tgt in xrange(18)]

sector = 0
for i in xrange(0, 10000):
    counter = i
    lock.acquire()
    tgt_dist = next_tgt_dist
    tgt_pk = next_tgt_pk
    lock.release()
    
    for m in xrange(18):
        next_tgt_dist[m] = next_tgt_dist[m] + (random()-0.5)*3
        next_tgt_pk[m] = next_tgt_pk[m] + (random()-0.5)*1
    
    restart = work.izl    
    lock.acquire()
    work = copy(vrmp)
    if work.izl != restart:
        sector = 0    
    if work.izl == 1 and work.kol == 1 and sector == 2:
        vrmp.izl = 2
    lock.release()
    
    if work.izl == 2:
        sleep(0.15)
        continue
        
    if work.izl == 1:    
        for m in xrange(0, 120):
            for n in xrange(0, 600):
                veer[m][n] = random()/(work.pow*5.0)
                #veer[m][n] = m + 0.001*n
            
        for m in xrange(18):
            if tgt_activity[m] > 0:
                centerots = (tgt_dist[m]/scales[work.scale])*600
                minots = centerots - 40
                maxots = centerots + 40 + 1
                if minots > 599: continue
                if minots < 0:
                    minots = 0
                if maxots > 600:
                    maxots = 600
                minpk = tgt_pk[m] - 4
                maxpk = tgt_pk[m] + 4 + 1
                centerpk = tgt_pk[m]
                if minpk < 0:
                    minpk = 0
                if maxpk > 120:
                    maxpk = 120
                    
                for k in xrange(minpk, maxpk):
                    for n in xrange(minots, maxots):
                        veer[k][n] = veer[k][n] + 1.5*math.exp((-(((n-centerots)**2)/5.0 + ((k-centerpk)**2)*5))/(work.time*40.0))
                        #        veer[int(tgt_pk)][n] = math.exp((-((n-300)**2))/40.0) + random()/10.0
    elif work.izl == 2:
        for m in xrange(0, 120):
            for n in xrange(0, 600):
                veer[m][n] = 0
    
    vrmppack = work.pack()
    amset = 0 if work.izl == 2 else 1<<sector #0x7
    pckg = struct.pack('<4HI2I2I' + '24s' + '3f2I2H', hedsend_header, hedsend_packid, hedsend_packcount, hedsend_packsize,
                counter, 0, 0, 
                amset, 
                0, 
                vrmppack,
                0.0, 0.0, 0.0, 600, 0,
                0, 0)
    udp.sendto(pckg, dataaddr)
    
    if beauto == 1:
        increment = 0
        for i in xrange(18):
            if tgt_asc[i] == -1:
                for tgt in xrange(18):
                    if tgt not in tgt_asc:
                        if tgt_activity[tgt] > 0 and tgt_pk[tgt] >= sector*40 and tgt_pk[tgt] <= (sector+1)*40 and tgt_dist[tgt] < scales[work.scale]:
                            tgt_asc[i] = tgt
    
    pckg = struct.pack('<2H', hedsend_header, 1)
    for j in xrange(0, 18):
        pckgasc = ''
        if work.izl == 1 and tgt_asc[j] >= 0:
            tgt_send = 1 if tgt_pk[tgt_asc[j]] >= sector*40 and tgt_pk[tgt_asc[j]] <= (sector+1)*40 and tgt_dist[tgt_asc[j]] < scales[work.scale] else 0
            pckgasc = struct.pack(packasc,
                        tgt_send,
                        0,
                        1,
                        0,
                        1,
                        0,
                        counter,
                        counter*10,
                        (tgt_dist[tgt_asc[j]]/scales[work.scale])*600,
                        tgt_dist[tgt_asc[j]],
                        tgt_pk[tgt_asc[j]],
                        tgt_pk[tgt_asc[j]] - 60,
                        10,
                        2,
                        1,
                        0.5,
                        0,0,0,
                        0,0,
                        next_tgt_dist[tgt_asc[j]],
                        next_tgt_pk[tgt_asc[j]],
                        0)
        else:
            #tgt_send = 1 if work.izl == 2 else 0
            pckgasc = struct.pack(packasc, 1,0,0,0,0,0, 0,0, 0.0,0,0,0,0,0,0,0,0,0,0, 0,0,0.0,0.0,0.0)
        pckg = pckg + pckgasc
    udp.sendto(pckg, dataaddr)
#    print '18 asc sended'    

    pckgmvo = ''
    for pk in xrange(0, obzor):
        inrow = pk/600
        incol = pk%600
        pckgmvo = pckgmvo + struct.pack('f', veer[inrow][incol])
        if ((pk+1)%blocks == 0):
            pckg = struct.pack('<2H', hedsend_header, (pk+1)/blocks + 1) + pckgmvo
            udp.sendto(pckg, dataaddr)
            pckgmvo = ''
#            print str(pk/blocks) + ': row=' + str(inrow) + ', incol=' + str(incol) + ', pk=' + str(pk)
            
#        print 'inner len = ' + str(len(pckg))
#    print 'veer sended'
    waits = [0.1, 0.146 , 0.292, 0.584, 0.876, 1.168 ]
    sector = (sector+1)%3
    sleep(waits[work.scale])
print 'Finished'
udp.close()
