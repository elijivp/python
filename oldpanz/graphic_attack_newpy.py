# -*- coding: utf-8 -*-
"""
Created on Tue Sep 17 17:29:35 2013

@author: Elijah
"""

from math import floor

CURRENT_MASTA = 6480
CURRENT_BIGMRUNES_COUNT = 6
TEST_BIGMRUNES_COUNT = 6

class rase:
    def __init__(self, name, health, passblock):
        self.name = name
        self.health = health
        self.passblock = passblock
    def __repr__(self):
        return str((self.name, self.health, self.passblock))


class dmg:
    def __init__(self, value, name, cost, blockable=True, stackable=True):
        self.value = value
        self.blockable = blockable
        self.name = name
        self.stackable = stackable
        self.stacklist = []
        self.cost = cost
        self.testblock = blockable
        
    def setresult(self, sl):
        self.stacklist = [floor(self.value*(s)) for s in sl]
        
    def __repr__(self):
        return str((self.value, self.blockable, self.name, self.stacklist, self.cost))
        
dmgs = [dmg(0.226, "LKM", 0.6),  dmg(0.278, "KERN", 0.8, True, False), dmg(1.756, "PKM", 1), dmg(1.445, "PROBIVASHKA", 1, False)]
dmgs[0].testblock = False
dmgs[1].testblock = False
dmgs[2].testblock = False

masta =  CURRENT_MASTA/(1 + CURRENT_BIGMRUNES_COUNT*0.02 + 0.05)
angledeviant = 1.0
amul = masta*(0.05)
runes = masta*(TEST_BIGMRUNES_COUNT*0.02)
prob = floor(masta + amul + runes)

print 'Start values: puremasta = ' + str(masta) + ', masta with (' + str(TEST_BIGMRUNES_COUNT) + ') runes = ' + str(prob)

for d in dmgs:
    y = [prob, prob, prob, prob, prob, prob, prob, prob, prob, prob]
    if d.stackable == True:
        for i in xrange(0,10):
            y[i] = (y[i-1] + y[0]*(0.075) if i > 0 else floor(prob))

    d.setresult(y)
    print 'Pure attack to face with ' + d.name + ': '
    print d.stacklist
    
rase_wizard = rase("wizard", 15000, 0.3)
rase_sorceress = rase("sorceress", 15000, 0.4)
rase_sapper = rase("sapper", 16000, 0.2)
rase_inquis = rase("inquisitor", 16200, 0.2)
rase_healer = rase("heal", 17000, 0.2)
rase_bers = rase("berserker", 27000, 0.1)

currentrase = rase_wizard
currentstack = 0

def dmgsort(x, y):
    xpassblock = 1 if not x.testblock else currentrase.passblock
    ypassblock = 1 if not y.testblock else currentrase.passblock
    if x.stacklist[currentstack]*xpassblock < y.stacklist[currentstack]*ypassblock:
        return -1
    if x.stacklist[currentstack]*xpassblock > y.stacklist[currentstack]*ypassblock:
        return 1
    return 0
    
def listsort(x, y):
    for a in xrange(0, min(len(x), len(y))):
        if x[a][1] < y[a][1]:
            return 1
        if x[a][1] > y[a][1]:
            return -1
    
    if len(x) < len(y):
        return 1
    return -1
       
    
def passtest():
    for i in xrange(0, 10):
        result = []
        global currentstack
        currentstack = i
        print '\nDAMAGE for stack ' + str(currentstack) + ': '
        dmgs.sort(dmgsort)
        defaultcountset = []
        for d in dmgs:
            dcs = int(10 - 10*d.cost + 1)
            defaultcountset.append(dcs)
        countset = defaultcountset[:]
        while (sum(countset) != 0):
            dmgsum = 0
            dmgset = []
            for n in xrange(0, 4):
                for t in xrange(0, countset[3-n]):
                    multiplier_byangle = angledeviant if dmgs[3-n].blockable and dmgs[3-n].stackable else 1
                    multiplier_byblock = 1 if not dmgs[3-n].testblock else currentrase.passblock
                    damage = dmgs[3-n].stacklist[i]*multiplier_byblock*multiplier_byangle
                    dmgsum = dmgsum + damage
                    dmgset.append((dmgs[3-n].name, floor(damage)))
                    if dmgsum > currentrase.health:
                        break
                if dmgsum > currentrase.health:
                    break
                
            if result.count(dmgset) == 0 and dmgsum > currentrase.health and len(dmgset) < 6:
                result.append(dmgset)
            for cs in xrange(0, 4):
                if countset[3 - cs] == 0:
                    countset[3 - cs] = defaultcountset[3 - cs]
                else:
                    countset[3 - cs] = countset[3 - cs] - 1
                    break
        result.sort(listsort)
        for r in result:
            print r
    
passtest()