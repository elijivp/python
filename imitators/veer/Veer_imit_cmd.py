from socket import *
from struct import *

str_main = pack('<i12h', 0xC0000000, 1,1,1,1,1,1,1,1,1,1,1,1)
str_asc = pack('<i4h2f2h', 0xC0100000, 1,1,1,1, 300, 40, 0, 1)
str_ping1 = pack('<ii', 0xC0E00000, 3333)
str_ping2 = pack('<ii', 0xA0E00000, 3333)

cmd = str_ping2
print len(cmd)
cmd = cmd + '\0'*(64 - len(cmd))
print len(cmd)


pribor6 = ('192.168.56.150', 0x2525)
s = socket(AF_INET, SOCK_STREAM)
s.connect(pribor6)

s.send(cmd)