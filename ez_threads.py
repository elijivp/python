from time import *
from thread import *

def f1(a, b):
    i = 0
    while i<5: 
        print 'ololo ' + str(a) + b
        sleep(0.5)
        i += 1
    
def f2(a, b):
    i = 0
    while i<5: 
        print 'ololo ' + str(a) + b
        sleep(0.4)
        i += 1
    
thr1 = start_new_thread(f1, (1, 'ololo'))
thr2 = start_new_thread(f2, (2, 'ololo'))


sleep(2)