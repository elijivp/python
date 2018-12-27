
import itertools as it
import math


def gens(A):
  counter = 0
  sublim = 0
  while sublim < len(A):
    dv = counter % len(A) + sublim
    # print counter % len(A), sublim, dv
    counter += 1
    if dv == len(A) - 1:
      sublim += 1
      counter = 0
    yield A[dv]
  return

def static_vars(**kwargs):
  def decorate(func):
    for k in kwargs:
      setattr(func, k, kwargs[k])
    return func
  return decorate

#TESTS = ('PM')
TESTS = ('NPM', )

#SET = ['A', 'B', 'C', 'D']
SET = ('A', 'B', 'C', 'D')
# SET = [1, 2, 3, 4]
#SET = (1, 2, 3, 4)
CHN = 2

        # 1. permutations
if 'PM' in TESTS:
  # A B C D
  # 4 4 4 4
  #  3 3 3
  #   2 2
  #    1
  print "Permutations (NO REPEAT) count = ", math.factorial(len(SET))
  for f in it.permutations(SET, len(SET)):
    print f

        # 2. selections
if 'SEL' in TESTS:
  # A B C D
  # 4 4 4 4
  #  4 4 4
  #   4 4
  #    4
  print "Selections (REPEAT) count = ", len(SET)**len(SET)
  for x in it.product(SET, SET, repeat=2):
    print x

        # 3. selections N
if 'NSEL' in TESTS:
  # A B C D
  #   4 4
  #    4
  print "Selections ', CHN, ' (REPEAT) count = ", len(SET) ** CHN
  for x in it.product(SET, repeat=2):
    print x

        # 4. permutations N
if 'NPM' in TESTS:
  # A B C D
  #   4 4
  #    3
  print "Permutations ', CHN,' (NO REPEAT) count = ", math.factorial(len(SET))/math.factorial(len(SET) - CHN)
  for f in it.permutations(SET, CHN):
    print f




#for f in it.combinations_with_replacement(SET, len(SET)):
#  print f