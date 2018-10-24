from struct import *
from math import sqrt

inname = "C:\\Elijah System\\TEMP\\dataOSO\\fhnA1_14.dat"
outname = "C:\\Elijah System\\TEMP\\dataOSO\\fhnA1_14.txt"

iters = 1
arrs = 225
smpls = 700
cmplx = 2
sof = 4


#chars = [ 8, 10, 12, 14, 16 ]
chars = [ 18, 20, 22, 24, 26 ]
xchars = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
for i in range(0,5):
    for j in range(0,5):
        xchars[i*5+j] = chars[j] + 45*(i)

print xchars

file = open(inname, "rb")
data = file.read(iters*arrs*smpls*cmplx*sof)

total = iters*arrs*smpls
print 'total data size = ' + str(total) + ' x ' + str(sof*cmplx) + '. Size of data = ' + str(len(data))

upkstring = str(total*cmplx) + 'f'
upk = unpack(upkstring, data)

file.close()

fout = open(outname, "w")
for i in range(0, iters):
    for j in xchars: #range(0,arrs):
        for k in range (0, smpls):
            for l in range (0, cmplx):
                cur = upk[i*arrs*smpls*cmplx + j*smpls*cmplx + k*cmplx + l]
                fout.write(str(cur))
                fout.write('\n')
fout.close()

#print upk[0]
print 'FINISHED'
