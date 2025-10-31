# -*- coding: utf-8 -*-
"""
Created on Mon Mar 30 12:40:22 2015

@author: Elijah
"""

x = [12.5, 12.5, 12, 12.5, 12, 12, 12.5, 12.5, 12.5, 12, 12.5, 12, 12.5, 12.5, 12.5, 12.5, 12.5, 12.5]

print len(x)

sum = 0
for a in (x):
    p = 8.75 #if a <= 13 else 8
    print p - (19.5 - a)
    sum += p - (19.5 - a)
    
print sum / 4

sys.exit(0)


import sys
#from pyparsing import Word, alphas, nums, OneOrMore, Group, Optional
from pyparsing import Word, Optional, OneOrMore, Group, ParseException, alphas, nums, alphanums, hexnums

print alphas
print hexnums
print alphanums
print nums

sys.exit(0)

caps = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowers = caps.lower()
digits = ".0123456789"
spaces = " "


filename = "testdata.txt"

#integer = Word(nums).setParseAction(lambda t:int(t[0]))
element = Word( caps, lowers )
integer = Word( digits ).setParseAction(lambda t:float(t[0]))
elementRef = Group( integer )
#chemicalFormula = OneOrMore( integer )
ptstring = OneOrMore(integer)

f = open(filename, "r")
try:
    for line in f:
        print line
        print ptstring.parseString(line)
        
finally:
    f.close()
    
    
    
#from pyparsing import *
#
#survey = '''GPS,PN1,LA52.125133215643,LN21.031048525561,EL116.898812'''
#
#number = Word(nums+'.').setParseAction(lambda t: float(t[0]))
#separator = Suppress(',')
#latitude = Suppress('LA') + number
#longitude = Suppress('LN') + number
#elevation = Suppress('EL') + number
#
#line = (Suppress('GPS,PN1,')
#        + latitude
#        + separator
#        + longitude
#        + separator
#        + elevation)
#
#print line.parseString(survey)
    