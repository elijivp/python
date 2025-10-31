from socket import *
from struct import *
from random import seed, random
from time import sleep
import math

seed()

udp = socket(AF_INET, SOCK_DGRAM)
udp.bind(('', 0x1E01))

udp.settimeout(10)

pribor6 = ('192.168.56.35', 0xBE01)
tgtcount = 18
scale = 1
scales = [0, 100, 200, 400, 600, 800]
scalop = [0, 3, 6, 12, 18, 24]

hedsend_header = 0xBE01
hedsend_packid = 0
hedsend_packcount = tgtcount+1
packstring = '<2H4H2I8f3fH2f'
hedsend_packsize = calcsize(packstring)

tgt_sample = 330.0 + random()*20
tgt_pk = 7.5

for i in xrange(0, 1000):
    counter = i
    pckg = pack('<4HI2I2Hf', hedsend_header, hedsend_packid, hedsend_packcount, hedsend_packsize,
                counter, 0, 0, scale, 0, 0.0)
    print 'header len = ' + str(len(pckg))
    udp.sendto(pckg, pribor6)
    for j in xrange(0, tgtcount):
        pckg = ''
        if j == 0:
            tgt_sample = 330.0 + random()*20
            tgt_pk = 7.5            
            next_tgt_sample = tgt_sample + i*5
            next_tgt_pk = tgt_pk + i*0.1
            pckg = pack(packstring, hedsend_header, j+1,
                    1,
                    0,
                    1,
                    0,
                    counter,
                    counter*10,
                    tgt_sample,
                    tgt_sample/scalop[scale],
                    tgt_pk,
                    tgt_pk - 60,
                    10,
                    2,
                    1,
                    0.5,
                    0,0,0,0,
                    next_tgt_sample,
                    next_tgt_pk
                    )
            #tgt_sample = next_tgt_sample
            #tgt_pk = next_tgt_pk
        else:
            pckg = pack(packstring, hedsend_header, j+1, 0,0,0,0,0,0,0.0,0,0,0,0,0,0,0,0,0,0,0,0.0,0)
        print 'inner len = ' + str(len(pckg))
        udp.sendto(pckg, pribor6)
    print 'sended, aftersleeping...'
    sleep(0.3)
print 'Finished'
udp.close()
