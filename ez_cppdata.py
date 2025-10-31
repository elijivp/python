
import numpy as np
import matplotlib.pyplot as plt

LEN = 193 + 64
FUNC01 = lambda x: np.exp(-abs(x*2 - 1.0 + 0.85))*1.0
FPL = 10   # floats per line

input = np.linspace(0, 1, LEN)
data = FUNC01(input)

# print descending

dcpp = 'float arrdata[] = { '
ctr, blen = 0, len(dcpp)
for d in data:
  dcpp += format(d, '.4f') + 'f, '
  ctr+=1
  if ctr % FPL == 0:
    dcpp += '\n' + ' '*blen
dcpp += ' };\n'

print dcpp

plt.plot(input, data , 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.show()