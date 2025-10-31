from socket import *
import struct
from thread import *
from time import sleep

#vrmp_izl = 1
#vrmp_kol = 1
#vrmp_scale = 1
#vrmp_pow = 1
#vrmp_type = 1
#vrmp_time = 1
#vrmp_raywidth = 1
#vrmp_raylook = 1
#vrmp_filter = 1
#vrmp_reserv1 = 0
#vrmp_reserv2 = 0
#vrmp_reserv3 = 0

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
        (self.izl, self.kol, self.scale, self.pow, self.type, self.time, self.raywidth, self.raylook, self.filter, self.reserv1, self.reserv2, self.reserv3) = struct.unpack('12h', s)
        
vrmp = VRMP()
contflag = 1

lock = allocate_lock()

def cmdhandler():
    pribor6 = ('192.168.56.150', 0x2525)
    
    global vrmp
    global contflag
    
    stopflag = 1
    while stopflag:
        s = socket(AF_INET, SOCK_STREAM)
        s.settimeout(300)
        try:
            s.connect(pribor6)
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
                #(vrmp_izl, vrmp_kol, vrmp_scale, vrmp_pow, vrmp_type, vrmp_time, vrmp_raywidth, vrmp_raylook, vrmp_filter, vrmp_reserv1, vrmp_reserv2, vrmp_reserv3) = unpack('<12h', content[:24])
                lock.acquire()
                vrmp.unpack(content[:24])
                lock.release()
                stopflag = 0
                print 'ololo, reseived: izl = ' + str(vrmp.izl) + ' filter = ' + str(vrmp.filter)
                break
        s.close()
    lock.acquire()
    contflag = 0
    lock.release()
    
start_new_thread(cmdhandler, ())
while 1:
    a = 1
    sleep(0.2)
    lock.acquire()
    finish = contflag
    lock.release()
    if finish == 0:
        break
