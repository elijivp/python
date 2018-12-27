#!/usr/bin/python
# print __name__
# print "hello world! 1"

def testfunc(num, *a):
    print num
    a = a + (3333,)
    print a

a = 2
b = a
c = 2

print a==b, a==c, b==c
print a is b, a is c, b is c
print 'hello world'
