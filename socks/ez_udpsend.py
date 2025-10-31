from socket import *
from struct import *
from time import sleep
udp = socket(AF_INET, SOCK_DGRAM)
udp.bind(('', 20001))

udp.settimeout(10)

codeS = 0x6F
codeM = 0x01
psize = calcsize('<2BHI9HB3HBB2HB2H')
csum = 0

GKOoffset = 100
GKOdepth = 5
SKPTANoffset = 250
SKPTANdepth = 5
SKPTLEBup = 2
SKPTLEBoffset = 250
SKPTLEBL = 3
SKPTLEBR = 3
SKPTLEBTRAVL = 50
beTRAL = 1
TRALkrilo = 50
TRALsetka = 50
TRALmaks = 50
TRALdatcount = 4
beNEVOD = 0
NEVODlength = 1500
NEVODheight = 500
NEVODdatcount = 2
NEVODdatdist1 = 1200
NEVODdatdist2 = 700

pckg = pack('<2BHI9HB3HBB2HB2H', codeS, codeM, psize, csum, 
            GKOoffset, GKOdepth, SKPTANoffset, SKPTANdepth, SKPTLEBup, SKPTLEBoffset,
            SKPTLEBL, SKPTLEBR, SKPTLEBTRAVL, beTRAL, TRALkrilo, TRALsetka,
            TRALmaks, TRALdatcount, beNEVOD, NEVODlength, NEVODheight,
            NEVODdatcount, NEVODdatdist1, NEVODdatdist2)
    
udp.sendto(pckg, ('192.168.56.150', 2013))
udp.sendto(pckg, ('192.168.56.150', 2012))

udp.close()
