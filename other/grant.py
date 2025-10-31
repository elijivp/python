# -*- coding: utf-8 -*-
"""
Created on Wed Dec 11 00:14:04 2019

@author: elijah
"""

F=8

def fpnk(C=2, D=80000, d=200):
  return F*C*(D/d)*4

def fppl(C=4, D=80000, d=200, H=400, h=20):
  return F*C*(D/d)*(H/h)*4

def zknk(C=2):
  return F*C*20*4

def zkpl(C=4, H=400, h=20):
  return F*C*20*(H/h)*4

print fpnk(), fppl(), zknk(), zkpl()

print (fpnk() + fppl() + zknk() + zkpl())