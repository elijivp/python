# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import os


N = int(input("Input N: "))

while 1:
    q = input("Input posbase or 0 for exit: ")
    if int(q) < 2:
        break

    q = int(q)    
    
    k = []
    qs = 1
    while 1:
        k.append(qs)
        qs *= q
        if qs > abs(N):
            break
        
    k = k[::-1]
    a = []
    NS = N
    for kp in k:
        a.append(int(NS / kp))
        NS = NS % kp
    
    S = 0
    for i in range(0, len(k)):
        S += k[i] * a[i]
        print( "q {}, a {}, sum {}".format( k[i], a[i], S ))
#    print(a)
    
print("Finished")
