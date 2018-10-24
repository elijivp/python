
import numpy as np



# def onescount(x):
#     cnt = 0
#     while x != 0:
#         if x % 10 == 1:
#             cnt+=1
#         x /= 10
#     return cnt

# def plus1(func):
#     def wrapper_plus1(x):
#         return func(x+2)
#     return wrapper_plus1
#@plus1
# plus1 = staticmethod(plus1)

def onescount(x):
    return (1 if x % 10 == 1 else 0) + (onescount(x/10) if x != 0 else 0)

# def onescount(x):
#     cnt = 0
#     while x != 0:
#         if x % 10 == 1:
#             cnt+=1
#         x /= 10
#     return cnt

cnt1 = 0

for x in xrange(1000000, 9999999):
   cnt1 += 1 if onescount(x) > 0 else 0

#print (onescount(1113213))
print cnt1