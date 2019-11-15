
import numpy as np

LINELEN = 10

def genlineRamp(lb, hb, ov=0, ovvalue=0.0):
  result = list(np.linspace(lb, hb, LINELEN - ov))
  # if ov:
  result.extend([ovvalue for x in xrange(ov)])
  return result

def genlineWide(value):
  return [value for x in xrange(LINELEN)]


descending = []
descending.append(genlineRamp(0.56, 0.9))
descending.append(genlineRamp(0.56, 0.9, 1, 0.5))
descending.append(genlineRamp(0.56, 0.9, 2, 0.5))

for x in xrange(11):
  descending.append(genlineRamp(0.56, 0.9, x))

# print descending

dcpp = ''
for d in descending:
  dcpp += '{ '
  for v in d:
    dcpp += format(v, '.4f') + 'f, '
  dcpp += ' },\n'

print dcpp
