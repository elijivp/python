from socket import *
import struct
import random
from time import sleep
from thread import *
from copy import copy
import math

random.seed()

udpok = socket(AF_INET, SOCK_DGRAM)
udpok.bind(('', 0x1E0A))
udpok.settimeout(10)

pribor6 = ('192.168.56.92')
okaddr = (pribor6, 0xBE0A)

pks = 120

hedok_header = 0xBE0A
hedok_packid = 0
packok = '<2H'+str(pks)+'f'
hedok_packsize = struct.calcsize(packok)

dataok = [0 for row in xrange(pks)]
randomok = [0 for i in xrange(12)]

for i in xrange(0, 100000):
    counter = i
        
    for m in xrange(0, 120):
        dataok[m] = random.random()*600

    for m in xrange(0, 12):
        randomok[m] = int(random.random()*2000000000)
    
    dataready = 2 #random.uniform(0, 3)
    pckg = struct.pack('<4HI2I' + 'I6H' + '12I', hedok_header, hedok_packid, 2 if dataready == 2 else 1, hedok_packsize,
                counter, 0, 0, 
                dataready, 
                1, 1, 1, 1, 1, 1,
                #random.uniform(0,2), random.uniform(0,2), random.uniform(0,2), random.uniform(0,2), random.uniform(0,2), random.uniform(0,2), 
                randomok[0], randomok[1], randomok[2], randomok[3], randomok[4], randomok[5], 
                randomok[6], randomok[7], randomok[8], randomok[9], randomok[10], randomok[11]
                )
    udpok.sendto(pckg, okaddr)
    
    if dataready == 2:
        pckg = struct.pack('<2H', hedok_header, 1)    
        pckgok = ''
        for pk in xrange(pks):
            pckgok = pckgok + struct.pack('f', dataok[pk])
        pckg = pckg + pckgok
        udpok.sendto(pckg, okaddr)

    sleep(10 if i%5 ==0 else 1.5)
    #sleep(1.3)
print 'Finished'
udpok.close()
