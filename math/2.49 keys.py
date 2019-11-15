
KEYS = ['a','b','c','d','e','f','g','h','i']

PPLCOUNT = 9
PPL = [[] for x in xrange(PPLCOUNT)]

ROUNDME = lambda x: x if x < PPLCOUNT else (x - PPLCOUNT)

for p in xrange(PPLCOUNT):
  PPL[p].append(KEYS[p])
  PPL[ROUNDME(p + 1)].append(KEYS[p])
  PPL[ROUNDME(p + 3)].append(KEYS[p])
  PPL[ROUNDME(p + 7)].append(KEYS[p])
  # for r in xrange(3):
  #   PPL[ROUNDME(p+r*4)].append(KEYS[p])

print PPL

SOBR = [0,1,3,4,5]

# check:
UNLOCKS = set()
for s in SOBR:
  for key in PPL[s]:
    UNLOCKS.add(key)

print UNLOCKS

CLOSED = []
for k in KEYS:
  if k not in UNLOCKS:
    CLOSED.append(k)

if len(CLOSED) > 0:
  print 'STILL LOCKED: ', CLOSED
else:
  print 'unlocked!'

# 126 ebat ego v rot zamkov!