from socket import *
from struct import *
from random import seed, random
from time import sleep
import math

seed()

udp = socket(AF_INET, SOCK_DGRAM)
udp.bind(('', 0x1E00))

udp.settimeout(10)

pribor6 = ('192.168.56.173', 0xBE00)
blocks = 300
obzor = 600*120

vrmp_izl = 1
vrmp_kol = 1
vrmp_scale = 1
vrmp_pow = 1
vrmp_type = 1
vrmp_time = 1
vrmp_raywidth = 1
vrmp_raylook = 1
vrmp_filter = 1
vrmp_reserv1 = 0
vrmp_reserv2 = 0
vrmp_reserv3 = 0

vrmp_packstring = '12H'

w = 10

#alphabet = [ [[0,w], [w, w+w],] ]


hedsend_header = 0xBE00
hedsend_packid = 0
hedsend_packcount = obzor/blocks+1
packstring = '<2H'+str(blocks)+'f'
hedsend_packsize = calcsize(packstring)

veer = [[0 for col in xrange(600)] for row in xrange(120)]

for i in xrange(0, 1000):
    counter = i
    for m in xrange(0, 120):
        for n in xrange(0, 600):
#            veer[m][n] = m + 0.001*n
            if m == counter%120:
                veer[m][n] = math.exp((-((n-300)**2))/40.0) + random()/10.0
            else:
                veer[m][n] = random()/10.0
    
    pckg = pack('<4HI2I2I' + vrmp_packstring + '3f2I', hedsend_header, hedsend_packid, hedsend_packcount, hedsend_packsize,
                counter, 0, 0, 0x7, 0, 
                vrmp_izl, vrmp_kol, vrmp_scale, vrmp_pow, vrmp_type, vrmp_time, vrmp_raywidth, vrmp_raylook, vrmp_filter, 
                vrmp_reserv1, vrmp_reserv2, vrmp_reserv3,
                0.0, 0.0, 0.0, 600, 0)
#    print 'header len = ' + str(len(pckg))
    udp.sendto(pckg, pribor6)
    for j in xrange(0, obzor/blocks):
        pckg = pack('<2H', hedsend_header, j+1)
        inrow = j/(600/blocks)
        incol = (j%(600/blocks))*blocks
        for pk in xrange(0, blocks):
#            print str(j) + ': row=' + str(inrow) + ', incol=' + str(incol) + ', pk=' + str(pk)
            pckg = pckg + pack('f', veer[inrow][incol + pk])
#        print 'inner len = ' + str(len(pckg))
        udp.sendto(pckg, pribor6)
    sleep(0.5)
print 'Finished'
udp.close()
