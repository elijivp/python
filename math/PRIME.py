
import os
import math

def is_prime(a):
    return all(a % i for i in xrange(2, a))

smpl = []
for i in range(2, 201):
    prt = map(lambda s: s if i % s == 0 else None, smpl)
    prt = filter(None, prt)
    # print "i = ", i, "; Smls: ", smpl, "Prt : ", prt
    print("{}: {}".format(i, prt))

    if len(prt) == 0:
        smpl.append(i)

print smpl

NUMS = [1920, 1080, 1280, 1024]
RSLT = []

for n in NUMS:
    sq = math.sqrt(n)
    rs = []
    ns = n
    for d in smpl:
        count = 0
        if d > sq:
            break
        while ns % d == 0:
            count += 1
            ns /= d
        if count:
#------------
            if d == 2 and count > 1:
                if count % 2 > 0:
                    rs.append((d, count % 2))
                rs.append((d*2, count/2))
            else:
                rs.append((d, count))
#------------
    RSLT.append((n, rs))
    #print n, rs

for r in RSLT:
    print r[0], r[1]

#   INTERVALS
# if len(smpl):
#     MINLEN = 6
#     rslt = []
#     for x in xrange(0, len(smpl) - 1):
#
#         for y in xrange(x + 1, len(smpl) - 1):
#             step = smpl[y] - smpl[x]
#             rloc = [smpl[x] , smpl[y]]
#             for i in xrange(2, MINLEN):
#                 # print i,rloc, step, smpl[x] + step * i,smpl[y::]
#                 if (smpl[x] + step * i) in smpl[y::]:
#                     rloc.append(smpl[x] + step*i)
#                     # print "Added", rloc
#                 else:
#                     break
#
#             if len(rloc) >= MINLEN:
#                 rslt.append((step, rloc))
#
#     print rslt

def testfn():
    val = 2 