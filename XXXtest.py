import itertools as it

from collections import namedtuple

Ct = namedtuple('contrter', 'a b c')

ct1 = Ct(3, 2, 2)
print ct1

a = ct1
print a.a, a.b


# for i in it.count(100):

# j = 0
# for i in it.cycle(xrange(2,20)):
#   print i
#   if j > 120:
#     break
#   j += 1

# for i in it.tee(it.repeat(3, 2), 2):
#   for j in i:
#     print j

